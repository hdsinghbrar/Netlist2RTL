#!/usr/bin/env python3
"""Yosys-based bounded RTL equivalence checker.

This compares two Verilog modules with matching ports by generating a Yosys
equivalence script around `equiv_make`, `equiv_simple`, and `equiv_status`.
For sequential designs, use --seq-cycles to control bounded sequential depth.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


MODULE_RE = re.compile(r"(\bmodule\s+)(\w+)")


def rename_first_module(src: Path, dst: Path, new_name: str) -> None:
    text = src.read_text()
    renamed = MODULE_RE.sub(rf"\g<1>{new_name}", text, count=1)
    dst.write_text(renamed)


def build_yosys_script(ref_v: Path, dut_v: Path, seq_cycles: int, prove: bool) -> str:
    steps = [
        f"read_verilog -sv {ref_v}",
        f"read_verilog -sv {dut_v}",
        "proc",
        "memory",
        "opt",
        "equiv_make ref_model dut_model equiv",
        "hierarchy -top equiv",
        "proc",
        "memory",
        "opt",
        f"equiv_simple -seq {seq_cycles}",
    ]
    if prove:
        steps.append(f"equiv_induct -seq {seq_cycles}")
    steps.extend(
        [
            "equiv_status -assert",
        ]
    )
    return "\n".join(steps) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Compare two RTL modules with Yosys equivalence checking.")
    ap.add_argument("--ref", required=True, type=Path, help="Reference/original RTL file.")
    ap.add_argument("--dut", required=True, type=Path, help="Recovered or LLM-refined RTL file.")
    ap.add_argument("--seq-cycles", type=int, default=10, help="Sequential depth for equiv_simple.")
    ap.add_argument("--prove", action="store_true", help="Also try equiv_induct after equiv_simple.")
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()

    yosys = shutil.which("yosys")
    if yosys is None:
        print(
            "ERROR: yosys is not installed or not on PATH.\n"
            "Install on Ubuntu with: sudo apt update && sudo apt install yosys\n"
            "Then verify with: yosys -V",
            file=sys.stderr,
        )
        return 2

    with tempfile.TemporaryDirectory(prefix="yosys_equiv_") as tmp:
        work = Path(tmp)
        ref_v = work / "ref.v"
        dut_v = work / "dut.v"
        script = work / "equiv.ys"

        rename_first_module(args.ref, ref_v, "ref_model")
        rename_first_module(args.dut, dut_v, "dut_model")
        script.write_text(build_yosys_script(ref_v, dut_v, args.seq_cycles, args.prove))

        print(f"[yosys] ref {args.ref} -> ref_model")
        print(f"[yosys] dut {args.dut} -> dut_model")
        print(f"[yosys] seq depth {args.seq_cycles}")
        result = subprocess.run([yosys, "-q", "-s", str(script)], text=True, capture_output=True)
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, file=sys.stderr, end="")

        if args.keep_workdir:
            keep = Path("output") / "yosys_equiv_last"
            keep.mkdir(parents=True, exist_ok=True)
            for src in (ref_v, dut_v, script):
                (keep / src.name).write_text(src.read_text())
            print(f"[yosys] kept generated files in {keep}")

        if result.returncode == 0:
            print("PASS: Yosys equivalence check completed with equiv_status -assert.")
            return 0
        print("FAIL: Yosys reported non-equivalence or could not complete the proof.")
        return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
