clear -all
set_elaborate_single_run_mode off

# Run this script from JasperGold with:
#   source formal/aspida_top_jasper.tcl
#
# It checks the currently recovered ASPIDA RTL. This is a partial formal
# milestone, not full ASPIDA equivalence against the original gate netlist.

cd /home/singh2hp/Desktop/netlist2rtl_tool

analyze -sv output/aspida_top_direct_rtl.v
analyze -sv formal/aspida_top_jasper_tb.sv

elaborate -top aspida_top_jasper_tb

# The checker properties use explicit event controls on recovered internal
# clock-like nets, so Jasper can infer the formal clock environment.
clock -infer
reset -none

prove -all
