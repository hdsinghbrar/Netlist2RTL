# Live LLM RTL Refiner

This folder adds a live Gemini API stage on top of the existing baseline flow.

The flow is:

```text
gate-level netlist
        -> src/netlist2rtl.py
        -> direct recovered RTL + IR JSON
        -> llm_live_refiner/live_refine_rtl.py
        -> LLM-refined candidate RTL
        -> equivalence checking
```

The LLM output is only a readability-oriented candidate. Do not treat it as final RTL until it is checked against the original netlist.

## Setup

Set your Gemini API key in the environment. Do not paste keys directly into command lines.

```bash
export GEMINI_API_KEY="your_api_key_here"
```

## Run From A Netlist

From the repository root:

```bash
python3 llm_live_refiner/live_refine_rtl.py \
  --netlist examples/simple_counter_netlist.v \
  --direct-rtl output/simple_counter_direct_rtl.v \
  --ir output/simple_counter_ir.json \
  --out output/simple_counter_llm_refined_rtl.v \
  --prompt-out output/simple_counter_live_prompt.md
```

For a multi-module netlist, add:

```bash
  --module your_top_module
```

## Run From Existing IR And Recovered RTL

If you already ran `src/netlist2rtl.py`, use:

```bash
python3 llm_live_refiner/live_refine_rtl.py \
  --ir output/simple_counter_ir.json \
  --direct-rtl output/simple_counter_rtl.v \
  --out output/simple_counter_llm_refined_rtl.v \
  --prompt-out output/simple_counter_live_prompt.md
```

## Test Without Calling The API

```bash
python3 llm_live_refiner/live_refine_rtl.py \
  --ir output/simple_counter_ir.json \
  --direct-rtl output/simple_counter_rtl.v \
  --out output/simple_counter_llm_refined_rtl.v \
  --prompt-out output/simple_counter_live_prompt.md \
  --dry-run
```

## Model Selection

The script defaults to `gemini-3.5-flash`. You can choose a different Gemini model:

```bash
  --model gemini-3.5-pro
```

The `--reasoning-effort` flag is kept for CLI compatibility, but Gemini's REST `generateContent` endpoint does not use it.

## Notes

- This script uses the Gemini `generateContent` REST API directly with Python's standard library.
- No extra Python package is required.
- Large netlists can produce large prompts and API costs.
- Always rotate any API key that was pasted into chat, logs, or shell history.
