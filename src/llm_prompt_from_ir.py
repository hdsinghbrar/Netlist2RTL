#!/usr/bin/env python3
"""Create a constrained LLM prompt from a recovered IR JSON.
The prompt asks an LLM to rewrite direct recovered RTL into cleaner semantic RTL without changing behavior.
"""
import argparse, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--ir', required=True, type=Path)
    ap.add_argument('--direct-rtl', required=True, type=Path)
    ap.add_argument('--out', required=True, type=Path)
    args=ap.parse_args()
    ir=json.loads(args.ir.read_text())
    rtl=args.direct_rtl.read_text()
    prompt=f"""You are assisting with gate-level-netlist reverse engineering.

Task: rewrite the direct recovered RTL into cleaner, human-readable RTL while preserving cycle-accurate behavior.

Rules:
1. Do not invent new input/output ports.
2. Preserve reset polarity/style exactly as shown.
3. You may group bit-level registers into vectors if the IR shows a register group.
4. You may introduce localparams for decoded FSM states only when state encodings are evident.
5. Do not remove rare conditions.
6. Return only Verilog RTL.
7. The result must be checked against the original netlist with equivalence checking.

Recovered IR summary:
{json.dumps(ir, indent=2)}

Direct recovered RTL:
```verilog
{rtl}
```
"""
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(prompt)
    print(f"Wrote LLM prompt to {args.out}")
if __name__=='__main__': main()
