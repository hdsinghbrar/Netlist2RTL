#!/usr/bin/env python3
"""Live Gemini-based RTL semantic refiner.

This script wraps the baseline netlist2rtl flow with an optional live Gemini
generateContent API call. It never replaces formal equivalence checking; the LLM
output is a readability-oriented candidate RTL.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
GEMINI_URL_TEMPLATE = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

DEVELOPER_INSTRUCTIONS = """You are assisting with gate-level-netlist reverse engineering.

Rewrite direct recovered RTL into cleaner, human-readable Verilog RTL while preserving cycle-accurate behavior.

Strict rules:
1. Do not invent, remove, or rename input/output ports.
2. Preserve reset polarity and reset style exactly.
3. Preserve clocking behavior exactly.
4. You may group bit-level registers into vectors only when the IR shows that grouping.
5. You may introduce localparams for decoded FSM states only when state encodings are evident.
6. Do not remove rare conditions, default behavior, or hold behavior.
7. Return only synthesizable Verilog RTL. Do not include Markdown fences or explanation.
8. The result is not final until it passes equivalence checking against the original netlist.
"""


def build_prompt(ir: dict[str, Any], direct_rtl: str) -> str:
    return f"""Recovered IR summary:
{json.dumps(ir, indent=2)}

Direct recovered RTL:
```verilog
{direct_rtl}
```
"""


def run_baseline_recovery(args: argparse.Namespace) -> None:
    if args.netlist is None:
        return
    if args.direct_rtl is None or args.ir is None:
        raise SystemExit("--netlist mode requires --direct-rtl and --ir output paths")

    cmd = [
        sys.executable,
        str(ROOT / "src" / "netlist2rtl.py"),
        "--netlist",
        str(args.netlist),
        "--out",
        str(args.direct_rtl),
        "--ir",
        str(args.ir),
    ]
    if args.module:
        cmd.extend(["--module", args.module])
    if args.out_module:
        cmd.extend(["--out-module", args.out_module])

    print("[recover]", " ".join(cmd))
    subprocess.run(cmd, check=True)


def extract_response_text(response: dict[str, Any]) -> str:
    chunks: list[str] = []
    for candidate in response.get("candidates", []):
        content = candidate.get("content", {})
        for part in content.get("parts", []):
            text = part.get("text")
            if isinstance(text, str):
                chunks.append(text)

    text = "\n".join(chunks).strip()
    if not text:
        raise RuntimeError(f"No text output found in API response: {json.dumps(response, indent=2)[:2000]}")
    return strip_markdown_fence(text)


def strip_markdown_fence(text: str) -> str:
    match = re.fullmatch(r"\s*```(?:verilog|systemverilog|sv)?\s*(.*?)\s*```\s*", text, re.S | re.I)
    if match:
        return match.group(1).strip() + "\n"
    return text.strip() + "\n"


def call_gemini_api(
    *,
    api_key: str,
    model: str,
    prompt: str,
    max_output_tokens: int,
    reasoning_effort: str | None,
    timeout: int,
) -> str:
    full_prompt = f"{DEVELOPER_INSTRUCTIONS}\n\n{prompt}"
    payload: dict[str, Any] = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": full_prompt,
                    }
                ],
            }
        ],
        "generationConfig": {
            "maxOutputTokens": max_output_tokens,
        },
    }
    if reasoning_effort:
        print("[warn] Gemini REST generateContent does not use --reasoning-effort; ignoring it.")

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        GEMINI_URL_TEMPLATE.format(model=model),
        data=body,
        headers={
            "x-goog-api-key": api_key,
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Gemini API HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Gemini API request failed: {exc}") from exc

    return extract_response_text(data)


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Recover direct RTL/IR, then call Gemini to produce semantic refined RTL.",
    )
    ap.add_argument("--netlist", type=Path, help="Optional input gate-level netlist. If set, baseline recovery runs first.")
    ap.add_argument("--module", help="Optional source module name for multi-module netlists.")
    ap.add_argument("--out-module", help="Optional module name for direct recovered RTL.")
    ap.add_argument("--ir", required=True, type=Path, help="IR JSON path. In --netlist mode this is written first.")
    ap.add_argument(
        "--direct-rtl",
        required=True,
        type=Path,
        help="Direct recovered RTL path. In --netlist mode this is written first.",
    )
    ap.add_argument("--out", required=True, type=Path, help="LLM-refined RTL output path.")
    ap.add_argument("--prompt-out", type=Path, help="Optional path to save the exact prompt sent to the LLM.")
    ap.add_argument("--model", default="gemini-3.5-flash", help="Gemini model ID to use.")
    ap.add_argument("--max-output-tokens", type=int, default=12000)
    ap.add_argument("--reasoning-effort", choices=["none", "low", "medium", "high", "xhigh"], default=None)
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--dry-run", action="store_true", help="Build/write the prompt but do not call the API.")
    return ap.parse_args()


def main() -> None:
    args = parse_args()
    run_baseline_recovery(args)

    ir = json.loads(args.ir.read_text())
    direct_rtl = args.direct_rtl.read_text()
    prompt = build_prompt(ir, direct_rtl)

    if args.prompt_out:
        args.prompt_out.parent.mkdir(parents=True, exist_ok=True)
        args.prompt_out.write_text(prompt)
        print(f"[prompt] wrote {args.prompt_out}")

    if args.dry_run:
        print("[dry-run] skipped Gemini API call")
        return

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise SystemExit("Set GEMINI_API_KEY in your environment before running live refinement.")

    refined = call_gemini_api(
        api_key=api_key,
        model=args.model,
        prompt=prompt,
        max_output_tokens=args.max_output_tokens,
        reasoning_effort=args.reasoning_effort,
        timeout=args.timeout,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(refined)
    print(f"[gemini] wrote refined RTL to {args.out}")
    print("[note] run equivalence checking before trusting the LLM-refined RTL")


if __name__ == "__main__":
    main()
