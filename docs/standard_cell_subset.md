# Supported standard-cell subset

The baseline parser recognizes named-port Verilog instances for these families:

- `INV`, `BUF`
- `AND`, `NAND`, `OR`, `NOR`, `XOR`, `XNOR`
- ASPIDA-style lowercase drive-strength variants such as `inv_2`,
  `buf_16`, `and2_1`, `nand2_2`, `nor2_1`, `mux2_4`
- `.x(...)` output pins, plus `.a/.b/.c/.d`, `.d0/.d1/.d2/.d3`,
  and `.sl/.sl0/.sl1` input pins
- `MUX2` / `MX2` and `MUX4` / `MX4`
- `AOI21`, `AOI22`, `OAI21`, `OAI22`
- `MUX2I` (inverted-output mux2), `OAI221`, `AOI211`, `OAI31`, `OA21`, `OA211`
- `INBUF3` / `IOBUF3` pad receive path (`.di(...) = .pad(...)`); the drive side
  (`.do`/`.en` -> `.pad`) is tri-state/inout and is not modeled yet
- D flip-flops with common pins: `D`, `CK`/`CLK`, `Q`
- ASPIDA-style DFF variants such as `dffpr_*` with `.q/.d/.ck/.rb`
- Async reset/set pins: `RN`, `RSTN`, `RB`, `R`, `RST`, `SN`, `SETN`, `S`, `SET`
- Textbook-style aliases such as `VAND`, `VNAND`, `VOR`, `VNOR`, `VNOT`
  with pins like `.in0`, `.in1`, `.in`, and `.out`
- `PDFF` with lowercase textbook pins such as `.clk`, `.d`, `.q`,
  `.clrbar`, and `.prebar`

The benchmarks use a small generic library with cells like `AND2_X1`, `MUX2_X1`, and `DFFR_X1`.
For larger synthesized netlists, the JSON IR now includes a `coverage` section with mapped
combinational cells, mapped FFs, unmapped cells, and a `net_graph_summary`.

## Recognition architecture

Cell recognition is now centralized in `src/netlist2rtl.py` as a small semantic library layer:

- `GENERIC_GATE_RULES` maps gate families such as `AND`, `NAND`, `OR`, `NOR`, `XOR`, and `XNOR`
- `PREFIX_CELL_RULES` maps prefix-style families such as `INV*`, `BUF*`, and textbook `VNOT`
- `EXACT_CELL_RULES` maps exact multi-input patterns such as `MUX2`, `MUX4`, `AOI21`, `OAI22`,
  `MUX2I`, `OAI221`, `AOI211`, `OAI31`, `OA21`, `OA211`, and the `INBUF3`/`IOBUF3` pad receive path
- `FF_PIN_ALIASES` maps flip-flop pin styles such as `.D/.CK/.Q`, `.d/.ck/.q`, `.rb`, `.prebar`

The parser first normalizes cell names by removing drive-strength suffixes and uppercasing them.
For example, `nand2_1` becomes `NAND2`, `mux2_4` becomes `MUX2`, and `VAND` becomes `AND`.
Then `rule_for_cell()` selects the matching semantic rule, and `build_expr_from_rule()` converts
that rule into an RTL expression object.

This makes adding new cells a controlled library-mapping task instead of scattering more ad hoc
checks throughout the parser.

As of the latest pass, ASPIDA_top coverage is 894/961 instances mapped (877 comb + 17 FF),
67 unmapped, down from 304 unmapped before `MUX2I`/`OAI221`/`AOI211`/`OAI31`/`OA21`/`OA211`/
`INBUF3`/`IOBUF3` were added. The boolean formulas for the new AOI/OAI-family rules were
cross-checked against an independent brute-force truth table over all input combinations
(see `git log` / session notes), not just derived by analogy.

Remaining known ASPIDA blockers, by category:

- **Genuinely ambiguous polarity, deliberately not guessed**: `nand2i_*`, `nor2i_*`,
  `nand3i_*`, `or3i_*` (8 instances). Unlike the AOI/OAI family these have no validated
  non-`i` sibling in this library to anchor the polarity against — could be inverted-output,
  inverted-input, or a same-function layout variant. Needs either a Liberty/.lib source from
  the ASPIDA distribution or an isolated single-instance LEC check before adding semantics.
- **Pad cells with no `di` pin wired** (drive-only instances): `iobuf3_16_12` (22 remaining).
  Needs inout/tri-state port modeling, not just another CellRule.
- **Negative-edge / inverted-Q flip-flops**: `dffn_*` (2 instances). Needs a clock-edge-polarity
  field on `FF` plus inverted-Q support — a small but real change to the sequential model, not
  a gate-rule addition. Bundle with latch modeling.
- **Asynchronous primitives, not ordinary combinational gates**: `C_gate2*` (Muller C-elements,
  10 instances) and `mutex*` (async arbiter primitives, 2 instances). A C-element is stateful
  (`out' = a&b | out&(a|b)`) and a mutex is a metastability-filtering primitive that arguably
  should be recognized and instantiated as-is rather than decompiled to RTL at all.
- **Hierarchy**: sub-module instances such as `aspida_net_core`, `DLX_sync_desync`,
  `mem_if`, `mem_load`, `delay_shifter`, `controller_d*`, `sram_latency*`, and the
  `sram2k_pin` memory macro are landing in "unmapped" only because the parser reads a single
  flat top-module body. Confirmed by checking the full file: these module names have real
  `module ... endmodule` bodies elsewhere in `ASPIDA_top.v`.
- latch families such as `latn*`, `latnr*`, `mlatnr*`, and `smlatnr*` (not yet seen in the
  flattened top module; expected to surface once hierarchy parsing recurses into sub-modules)

Suggested ASPIDA recovery roadmap:

1. Add exact semantics for the highest-count unmapped cell families reported in `aspida_top_ir.json`.
2. Add multi-output cell support for pad/inout cells such as `iobuf3_*`.
3. Add latch modeling for `latn*`, `latnr*`, `mlatnr*`, and scan-latch variants.
4. Build a real graph IR with drivers, loads, SCCs, register boundaries, and hierarchy edges.
5. Flatten or summarize hierarchy modules before Boolean lifting.
6. Use small-cone Boolean recovery only near simple outputs/register D inputs.
7. Use graph pattern recognition for mux trees, scan chains, arbiters, async handshakes, and memory/Wishbone interfaces.
8. Emit semantic RTL modules rather than one giant direct-assignment file.
9. Prove each recovered module or cone against the gate netlist using JasperGold.

## Graph, AIG, BDD, and GNN direction

The tool can now emit a graph-oriented IR with:

```bash
python3 src/netlist2rtl.py \
  --netlist advanced_benchmarks/ASPIDA_top.v \
  --module ASPIDA_top \
  --out output/aspida_top_direct_rtl.v \
  --ir output/aspida_top_ir.json \
  --graph-ir output/aspida_top_graph_ir.json \
  --aig-ir output/aspida_top_aig_ir.json
```

This creates instance nodes, net nodes, and driver/load edges. It is intended as the bridge
toward graph algorithms, AIG/BDD conversion, and future GNN experiments.

The graph IR also includes:

- strongly connected components, useful for finding feedback, latches, arbiters, and async loops
- high-fanout nets, useful for clock/reset/enable/buffer-tree recognition
- bounded backward cone summaries for outputs and recovered FF D-inputs

The AIG IR emits AND/inverter graphs for small recovered Boolean cones. It only covers logic that
the current semantic mapper has already recovered; unmapped cells and large hierarchical regions
still require graph/hierarchy recovery first.

Terminology:

- **BDD** means Binary Decision Diagram. It is a canonical graph representation of a Boolean
  function for a fixed variable order. BDDs are useful for equivalence and simplification of
  small or medium Boolean cones, but they can grow very large for arithmetic/datapath logic.
- **AIG** means And-Inverter Graph. It represents logic using only AND nodes and inversion
  markers. AIGs are common in synthesis/formal tools because they scale well and support
  rewriting, hashing, SAT sweeping, and equivalence checking.
- **GNN** means Graph Neural Network. A GNN can learn patterns from graph structure, such as
  mux trees, adders, counters, scan chains, arbiters, memories, or control FSM regions. For
  this project, GNNs should be used as a classifier or suggester, with formal verification used
  to prove the final recovered RTL.

Recommended research split:

- Use graph IR for structural parsing and cone extraction.
- Use AIGs for scalable Boolean normalization and equivalence checking.
- Use BDDs selectively for small cones where canonical Boolean forms are helpful.
- Use GNNs for semantic labeling: "this region looks like a mux tree", "this is a scan chain",
  "this is an adder", "this is an async handshake controller".
- Use JasperGold/Yosys/formal tools to validate or reject the lifted RTL.
