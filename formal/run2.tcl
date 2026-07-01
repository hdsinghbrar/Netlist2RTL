# =============================================================================
# run_jg.tcl — Jasper Gold Formal Verification Script
# Design     : adder_array_top  (N=32, N_UNITS=32)
#
# Usage (batch mode):
#   jaspergold -batch -tcl run_jg.tcl
#
# To override the SVA file from the command line:
#   jaspergold -batch -tcl run_jg.tcl -define SVA_FILE my_sva.sv
# =============================================================================

# --- Timestamp via exec date -------------------------------------------
set timestamp    [exec date "+%Y-%m-%d %H:%M:%S"]
set timestamp_fn [exec date "+%Y%m%d_%H%M%S"]

# --- SVA file (overridable from command line with -define) -------------
if {[info exists SVA_FILE]} {
    set sva_file $SVA_FILE
} else {
    set sva_file "formal/adder_array_top_sva.sv"
}

set output_file "jasper_results_${timestamp_fn}.log"

# --- Analyze RTL + SVA -------------------------------------------------
analyze -sv output/full_adder.v output/ripple_adder.v formal/adder_array_top.v $sva_file

# --- Elaborate ---------------------------------------------------------
elaborate -top adder_array_top \
          -bbox_mul 8          \
          -parameter N 32      \
          -parameter N_UNITS 32

# --- Clock & Reset -----------------------------------------------------
clock clk
reset -expression {reset}

# --- Run all assertions ------------------------------------------------
prove -all

# --- Write results to output file --------------------------------------
