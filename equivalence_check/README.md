# Equivalence Checking

This folder contains a quick simulation-based equivalence checker for comparing:

- original RTL vs direct recovered RTL
- original RTL vs LLM-refined RTL
- direct recovered RTL vs LLM-refined RTL

It uses `iverilog` and `vvp`, which are already available in this workspace.

This is a randomized simulation check, not a formal proof. For final research claims, add formal equivalence checking with Yosys or a commercial formal tool.

## Yosys-Based Check

Install Yosys:

```bash
sudo apt update
sudo apt install yosys
yosys -V
```

Then run:

```bash
python3 equivalence_check/compare_rtl_yosys.py \
  --ref output/simple_counter_llm_refined_rtl.v \
  --dut output/simple_counter_direct_rtl.v \
  --seq-cycles 10
```

For a stronger attempt, add induction:

```bash
python3 equivalence_check/compare_rtl_yosys.py \
  --ref output/simple_counter_llm_refined_rtl.v \
  --dut output/simple_counter_direct_rtl.v \
  --seq-cycles 10 \
  --prove
```

## Simple Counter Examples

Compare the direct recovered RTL against the LLM-refined RTL:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref output/simple_counter_llm_refined_rtl.v \
  --dut output/simple_counter_direct_rtl.v \
  --cycles 100
```

If you have an original RTL file, compare it against the direct recovered RTL:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref path/to/original_simple_counter.v \
  --dut output/simple_counter_direct_rtl.v \
  --cycles 100
```

Then compare the same original RTL against the LLM-refined RTL:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref path/to/original_simple_counter.v \
  --dut output/simple_counter_llm_refined_rtl.v \
  --cycles 100
```

## Options

Use a different clock/reset name:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref original.v \
  --dut recovered.v \
  --clock clk \
  --reset rst_n
```

For active-high reset:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref original.v \
  --dut recovered.v \
  --reset-active-high
```

Keep generated renamed RTL/testbench files for debugging:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref original.v \
  --dut recovered.v \
  --keep-workdir
```

## Visual Waveform Check

Generate a VCD waveform:

```bash
python3 equivalence_check/compare_rtl_sim.py \
  --ref output/simple_counter_llm_refined_rtl.v \
  --dut output/simple_counter_direct_rtl.v \
  --cycles 20 \
  --vcd output/simple_counter_equiv.vcd
```

Open it in GTKWave:

```bash
gtkwave output/simple_counter_equiv.vcd
```

Look for:

- `count_ref` and `count_dut` changing identically.
- reset bringing both designs to the same value.
- no `MISMATCH` line in the terminal output.
