clear -all

analyze -sv output/magnitude_original_direct_rtl.v
analyze -sv formal/magnitude_comparator_jasper_tb.sv

elaborate -top magnitude_comparator_jasper_tb

clock -none
reset -none

prove -all

report -property -all
