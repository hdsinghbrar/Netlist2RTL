module simple_counter (
    clk,
    rst_n,
    en,
    count
);
    input clk;
    input rst_n;
    input en;
    output [1:0] count;

    wire n0;
    wire n1;
    wire d0;
    wire d1;

    XOR2_X1 U0 (.A(count[0]), .B(en), .Z(d0));
    AND2_X1 U1 (.A(count[0]), .B(en), .Z(n0));
    XOR2_X1 U2 (.A(count[1]), .B(n0), .Z(d1));
    DFFR_X1 Q0 (.D(d0), .CK(clk), .RN(rst_n), .Q(count[0]));
    DFFR_X1 Q1 (.D(d1), .CK(clk), .RN(rst_n), .Q(count[1]));
endmodule