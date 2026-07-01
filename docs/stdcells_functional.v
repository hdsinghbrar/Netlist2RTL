// Minimal functional standard-cell models used by the included benchmarks.
module INV_X1(input A, output Y); assign Y = ~A; endmodule
module BUF_X1(input A, output Y); assign Y = A; endmodule
module AND2_X1(input A, input B, output Y); assign Y = A & B; endmodule
module NAND2_X1(input A, input B, output Y); assign Y = ~(A & B); endmodule
module OR2_X1(input A, input B, output Y); assign Y = A | B; endmodule
module XOR2_X1(input A, input B, output Y); assign Y = A ^ B; endmodule
module XNOR2_X1(input A, input B, output Y); assign Y = ~(A ^ B); endmodule
module MUX2_X1(input A, input B, input S, output Y); assign Y = S ? B : A; endmodule
module DFF_X1(input D, input CK, output reg Q); always @(posedge CK) Q <= D; endmodule
module DFFR_X1(input D, input CK, input RN, output reg Q); always @(posedge CK or negedge RN) if (!RN) Q <= 1'b0; else Q <= D; endmodule
