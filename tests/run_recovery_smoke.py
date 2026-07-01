#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'benchmark_manifest.json').read_text())
failed = False
for item in manifest:
    b = item['benchmark']
    out = ROOT / 'outputs' / f'{b}_smoke_recovered.v'
    ir = ROOT / 'outputs' / f'{b}_smoke_ir.json'
    cmd = [sys.executable, str(ROOT/'src/netlist2rtl.py'), '--netlist', str(ROOT/item['netlist']), '--out', str(out), '--ir', str(ir)]
    print('[run]', ' '.join(cmd))
    r = subprocess.run(cmd, text=True, capture_output=True)
    print(r.stdout)
    if r.returncode != 0:
        print(r.stderr)
        failed = True
        continue
    data = json.loads(ir.read_text())
    if len(data['flipflops']) != item['flipflops']:
        print(f"FF count mismatch for {b}: {len(data['flipflops'])} != {item['flipflops']}")
        failed = True
    if 'module recovered_' not in out.read_text():
        print(f"Recovered RTL missing module header for {b}")
        failed = True
if failed:
    sys.exit(1)
print('All smoke tests passed.')
