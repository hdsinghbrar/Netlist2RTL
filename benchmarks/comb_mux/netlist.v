module comb_mux_netlist (
    a,
    b,
    sel,
    invert,
    y,
    parity
);
    input [3:0] a;
    input [3:0] b;
    input sel, invert;
    output [3:0] y;
    output parity;
    wire n0000, n0001, n0002, n0003, n0004, n0005, n0006, n0007;
    wire n0008, n0009, n0010;

    MUX2_X1 U_MUX2_X1_0000 (.A(a[0]), .B(b[0]), .S(sel), .Y(n0000));
    INV_X1 U_INV_X1_0001 (.A(n0000), .Y(n0001));
    MUX2_X1 U_MUX2_X1_0002 (.A(n0000), .B(n0001), .S(invert), .Y(y[0]));
    MUX2_X1 U_MUX2_X1_0003 (.A(a[1]), .B(b[1]), .S(sel), .Y(n0002));
    INV_X1 U_INV_X1_0004 (.A(n0002), .Y(n0003));
    MUX2_X1 U_MUX2_X1_0005 (.A(n0002), .B(n0003), .S(invert), .Y(y[1]));
    MUX2_X1 U_MUX2_X1_0006 (.A(a[2]), .B(b[2]), .S(sel), .Y(n0004));
    INV_X1 U_INV_X1_0007 (.A(n0004), .Y(n0005));
    MUX2_X1 U_MUX2_X1_0008 (.A(n0004), .B(n0005), .S(invert), .Y(y[2]));
    MUX2_X1 U_MUX2_X1_0009 (.A(a[3]), .B(b[3]), .S(sel), .Y(n0006));
    INV_X1 U_INV_X1_0010 (.A(n0006), .Y(n0007));
    MUX2_X1 U_MUX2_X1_0011 (.A(n0006), .B(n0007), .S(invert), .Y(y[3]));
    XOR2_X1 U_XOR2_X1_0012 (.A(y[0]), .B(y[1]), .Y(n0008));
    XOR2_X1 U_XOR2_X1_0013 (.A(n0008), .B(y[2]), .Y(n0009));
    XOR2_X1 U_XOR2_X1_0014 (.A(n0009), .B(y[3]), .Y(n0010));
    BUF_X1 U_BUF_X1_0015 (.A(n0010), .Y(parity));
endmodule
