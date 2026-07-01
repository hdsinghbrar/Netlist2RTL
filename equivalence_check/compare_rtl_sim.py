#!/usr/bin/env python3
"""Simulation-based RTL equivalence checker.

This is a lightweight checker for comparing two Verilog RTL modules with the
same port names. It renames both modules into a generated testbench, applies
reset, drives random input stimulus, and compares outputs cycle by cycle.

It is not a proof. Use formal equivalence for final signoff.
"""
from __future__ import annotations

import argparse
import random
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path


COMMENT_RE = re.compile(r"//.*?$|/\*.*?\*/", re.S | re.M)


@dataclass
class Port:
    name: str
    direction: str
    width: int = 1


def strip_comments(text: str) -> str:
    return COMMENT_RE.sub("", text)


def split_names(blob: str) -> list[str]:
    names: list[str] = []
    for raw in blob.split(","):
        name = raw.strip()
        if not name:
            continue
        name = re.sub(r"=.*$", "", name).strip()
        name = re.sub(r"\b(wire|reg|logic|signed|unsigned)\b", "", name).strip()
        name = re.sub(r"^\[[^\]]+\]\s*", "", name).strip()
        if name:
            names.append(name)
    return names


def width_from_range(msb: str | None, lsb: str | None) -> int:
    if msb is None or lsb is None:
        return 1
    return abs(int(msb) - int(lsb)) + 1


def parse_module(path: Path) -> tuple[str, list[Port]]:
    text = strip_comments(path.read_text())
    match = re.search(r"\bmodule\s+(\w+)\s*\((.*?)\)\s*;(.*?)\bendmodule\b", text, re.S)
    if not match:
        raise ValueError(f"No Verilog module found in {path}")
    module_name, header, body = match.groups()
    module_text = f"{header};\n{body}"

    by_name: dict[str, Port] = {}
    decl_re = re.compile(
        r"\b(input|output)\b\s*(?:wire|reg|logic)?\s*(?:signed|unsigned)?\s*"
        r"(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*([^;]+?)(?=;|\)|,?\s*(?:input|output)\b)",
        re.S,
    )
    for direction, msb, lsb, names_blob in decl_re.findall(module_text):
        width = width_from_range(msb or None, lsb or None)
        for name in split_names(names_blob):
            by_name[name] = Port(name=name, direction=direction, width=width)

    if not by_name:
        raise ValueError(f"No input/output declarations found in {path}")

    ordered_names = [name.strip() for name in header.replace("\n", " ").split(",")]
    ordered_ports = [by_name[name] for name in ordered_names if name in by_name]
    for name, port in by_name.items():
        if name not in {p.name for p in ordered_ports}:
            ordered_ports.append(port)
    return module_name, ordered_ports


def rename_first_module(src: Path, dst: Path, new_name: str) -> None:
    text = src.read_text()
    renamed = re.sub(r"(\bmodule\s+)(\w+)", rf"\g<1>{new_name}", text, count=1)
    dst.write_text(renamed)


def verilog_decl(kind: str, port: Port, suffix: str = "") -> str:
    rng = f"[{port.width - 1}:0] " if port.width > 1 else ""
    return f"    {kind} {rng}{port.name}{suffix};"


def build_testbench(
    *,
    ports: list[Port],
    ref_module: str,
    dut_module: str,
    cycles: int,
    seed: int,
    clock: str,
    reset: str,
    reset_active_low: bool,
    vcd_path: Path | None,
) -> str:
    inputs = [p for p in ports if p.direction == "input"]
    outputs = [p for p in ports if p.direction == "output"]
    driven_inputs = [p for p in inputs if p.name != clock and p.name != reset]

    lines: list[str] = ["`timescale 1ns/1ps", "module tb;"]
    for p in inputs:
        lines.append(verilog_decl("reg", p))
    for p in outputs:
        lines.append(verilog_decl("wire", p, "_ref"))
        lines.append(verilog_decl("wire", p, "_dut"))
    lines.append("")

    def inst(module: str, suffix: str) -> None:
        conns = []
        for p in ports:
            sig = p.name if p.direction == "input" else f"{p.name}_{suffix}"
            conns.append(f".{p.name}({sig})")
        lines.append(f"    {module} u_{suffix} ({', '.join(conns)});")

    inst(ref_module, "ref")
    inst(dut_module, "dut")
    lines.append("")
    if vcd_path is not None:
        lines.append("    initial begin")
        lines.append(f"        $dumpfile(\"{vcd_path}\");")
        lines.append("        $dumpvars(0, tb);")
        lines.append("    end")
        lines.append("")
    lines.append("    integer cycle;")
    lines.append(f"    initial cycle = 0;")
    lines.append(f"    initial {clock} = 1'b0;")
    lines.append(f"    always #5 {clock} = ~{clock};")
    lines.append("")
    lines.append("    initial begin")
    lines.append(f"        $display(\"SIM_EQUIV seed={seed} cycles={cycles}\");")
    lines.append(f"        {reset} = 1'b{0 if reset_active_low else 1};")
    for p in driven_inputs:
        lines.append(f"        {p.name} = {p.width}'d0;")
    lines.append("        repeat (3) @(posedge clk);")
    lines.append(f"        {reset} = 1'b{1 if reset_active_low else 0};")
    lines.append("    end")
    lines.append("")
    lines.append("    always @(negedge clk) begin")
    lines.append(f"        if ({reset} == 1'b{1 if reset_active_low else 0}) begin")
    for p in driven_inputs:
        lines.append(f"            {p.name} <= ${'random'};")
    lines.append("        end")
    lines.append("    end")
    lines.append("")
    lines.append("    always @(posedge clk) begin")
    lines.append(f"        if ({reset} == 1'b{1 if reset_active_low else 0}) begin")
    lines.append("            #1;")
    for p in outputs:
        lines.append(f"            if ({p.name}_ref !== {p.name}_dut) begin")
        lines.append(
            f"                $display(\"MISMATCH cycle=%0d output={p.name} ref=%b dut=%b\", "
            f"cycle, {p.name}_ref, {p.name}_dut);"
        )
        lines.append("                $finish;")
        lines.append("            end")
    lines.append("            cycle = cycle + 1;")
    lines.append(f"            if (cycle >= {cycles}) begin")
    lines.append("                $display(\"PASS: compared %0d cycles\", cycle);")
    lines.append("                $finish;")
    lines.append("            end")
    lines.append("        end")
    lines.append("    end")
    lines.append("endmodule")
    lines.append("")
    return "\n".join(lines)


def compatible_ports(ref_ports: list[Port], dut_ports: list[Port]) -> list[str]:
    errors: list[str] = []
    ref_by_name = {p.name: p for p in ref_ports}
    dut_by_name = {p.name: p for p in dut_ports}
    if set(ref_by_name) != set(dut_by_name):
        errors.append(f"Port-name mismatch: ref={sorted(ref_by_name)} dut={sorted(dut_by_name)}")
        return errors
    for name in sorted(ref_by_name):
        ref = ref_by_name[name]
        dut = dut_by_name[name]
        if ref.direction != dut.direction or ref.width != dut.width:
            errors.append(
                f"Port {name} mismatch: ref {ref.direction}[{ref.width}] "
                f"vs dut {dut.direction}[{dut.width}]"
            )
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Compare two RTL modules by randomized simulation.")
    ap.add_argument("--ref", required=True, type=Path, help="Reference/original RTL file.")
    ap.add_argument("--dut", required=True, type=Path, help="Recovered or LLM-refined RTL file.")
    ap.add_argument("--cycles", type=int, default=100, help="Number of post-reset cycles to compare.")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--clock", default="clk")
    ap.add_argument("--reset", default="rst_n")
    ap.add_argument("--reset-active-high", action="store_true")
    ap.add_argument("--vcd", type=Path, help="Optional VCD waveform output path for visual inspection.")
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()

    if shutil.which("iverilog") is None:
        print("ERROR: iverilog is required for simulation-based equivalence.", file=sys.stderr)
        return 2

    ref_name, ref_ports = parse_module(args.ref)
    dut_name, dut_ports = parse_module(args.dut)
    errors = compatible_ports(ref_ports, dut_ports)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 2

    port_names = {p.name for p in ref_ports}
    if args.clock not in port_names:
        print(f"ERROR: clock port {args.clock!r} was not found.", file=sys.stderr)
        return 2
    if args.reset not in port_names:
        print(f"ERROR: reset port {args.reset!r} was not found.", file=sys.stderr)
        return 2

    random.seed(args.seed)
    with tempfile.TemporaryDirectory(prefix="rtl_equiv_") as tmp:
        work = Path(tmp)
        ref_v = work / "ref.v"
        dut_v = work / "dut.v"
        tb_v = work / "tb.v"
        simv = work / "simv"
        vcd_path = args.vcd.resolve() if args.vcd else None
        if vcd_path is not None:
            vcd_path.parent.mkdir(parents=True, exist_ok=True)
        rename_first_module(args.ref, ref_v, "ref_model")
        rename_first_module(args.dut, dut_v, "dut_model")
        tb_v.write_text(
            build_testbench(
                ports=ref_ports,
                ref_module="ref_model",
                dut_module="dut_model",
                cycles=args.cycles,
                seed=args.seed,
                clock=args.clock,
                reset=args.reset,
                reset_active_low=not args.reset_active_high,
                vcd_path=vcd_path,
            )
        )

        compile_cmd = ["iverilog", "-g2012", "-o", str(simv), str(ref_v), str(dut_v), str(tb_v)]
        run_cmd = ["vvp", str(simv)]
        print(f"[info] ref module {ref_name} -> ref_model")
        print(f"[info] dut module {dut_name} -> dut_model")
        subprocess.run(compile_cmd, check=True)
        result = subprocess.run(run_cmd, text=True, capture_output=True)
        print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, file=sys.stderr, end="")
        if vcd_path is not None:
            print(f"[info] wrote waveform to {vcd_path}")

        if args.keep_workdir:
            keep = Path("output") / "equiv_last"
            keep.mkdir(parents=True, exist_ok=True)
            for src in (ref_v, dut_v, tb_v):
                (keep / src.name).write_text(src.read_text())
            print(f"[info] kept generated files in {keep}")

        if result.returncode != 0 or "MISMATCH" in result.stdout:
            return 1
        if "PASS:" not in result.stdout:
            print("ERROR: simulation ended without PASS.", file=sys.stderr)
            return 1
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
