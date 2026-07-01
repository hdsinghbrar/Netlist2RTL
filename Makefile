.PHONY: smoke recover-all prompt-large equiv-simple-counter equiv-simple-counter-wave equiv-simple-counter-yosys

smoke:
	python3 tests/run_recovery_smoke.py

recover-all:
	for b in benchmarks/*; do \
	  name=$$(basename $$b); \
	  python3 src/netlist2rtl.py --netlist $$b/netlist.v --out outputs/$${name}_recovered.v --ir outputs/$${name}_ir.json; \
	done

prompt-large:
	python3 src/llm_prompt_from_ir.py --ir outputs/large_mixed_datapath_ir.json --direct-rtl outputs/large_mixed_datapath_recovered.v --out outputs/large_mixed_datapath_llm_prompt.md

equiv-simple-counter:
	python3 equivalence_check/compare_rtl_sim.py --ref output/simple_counter_llm_refined_rtl.v --dut output/simple_counter_direct_rtl.v --cycles 100

equiv-simple-counter-wave:
	python3 equivalence_check/compare_rtl_sim.py --ref output/simple_counter_llm_refined_rtl.v --dut output/simple_counter_direct_rtl.v --cycles 20 --vcd output/simple_counter_equiv.vcd

equiv-simple-counter-yosys:
	python3 equivalence_check/compare_rtl_yosys.py --ref output/simple_counter_llm_refined_rtl.v --dut output/simple_counter_direct_rtl.v --seq-cycles 10
