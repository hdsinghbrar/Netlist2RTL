module fsm_counter_netlist (
    clk,
    rst_n,
    start,
    count,
    done,
    state_dbg
);
    input clk, rst_n, start;
    output [3:0] count;
    output done;
    output [1:0] state_dbg;
    wire n0000, n0001, n0002, n0003, n0004, n0005, n0006, n0007;
    wire n0008, n0009, n0010, n0011, n0012, n0013, n0014, n0015;
    wire n0016, n0017, n0018, n0019, n0020, n0021, n0022, n0023;
    wire n0024, n0025, n0026, n0027, n0028, n0029, n0030, n0031;
    wire n0032, n0033, n0034, n0035, n0036, n0037, n0038, n0039;
    wire n0040, n0041, n0042, n0043, n0044, n0045, n0046, n0047;
    wire n0048, n0049, n0050, n0051, n0052;

    INV_X1 U_INV_X1_0000 (.A(state_dbg[1]), .Y(n0000));
    INV_X1 U_INV_X1_0001 (.A(state_dbg[0]), .Y(n0001));
    AND2_X1 U_AND2_X1_0002 (.A(n0000), .B(n0001), .Y(n0002));
    INV_X1 U_INV_X1_0003 (.A(state_dbg[1]), .Y(n0003));
    AND2_X1 U_AND2_X1_0004 (.A(n0003), .B(state_dbg[0]), .Y(n0004));
    INV_X1 U_INV_X1_0005 (.A(state_dbg[0]), .Y(n0005));
    AND2_X1 U_AND2_X1_0006 (.A(state_dbg[1]), .B(n0005), .Y(n0006));
    INV_X1 U_INV_X1_0007 (.A(count[1]), .Y(n0007));
    INV_X1 U_INV_X1_0008 (.A(count[2]), .Y(n0008));
    AND2_X1 U_AND2_X1_0009 (.A(count[0]), .B(n0007), .Y(n0009));
    AND2_X1 U_AND2_X1_0010 (.A(n0009), .B(n0008), .Y(n0010));
    AND2_X1 U_AND2_X1_0011 (.A(n0010), .B(count[3]), .Y(n0011));
    MUX2_X1 U_MUX2_X1_0012 (.A(1'b0), .B(1'b1), .S(start), .Y(n0012));
    MUX2_X1 U_MUX2_X1_0013 (.A(1'b1), .B(1'b0), .S(n0011), .Y(n0013));
    MUX2_X1 U_MUX2_X1_0014 (.A(1'b0), .B(1'b0), .S(start), .Y(n0014));
    MUX2_X1 U_MUX2_X1_0015 (.A(1'b0), .B(n0012), .S(n0002), .Y(n0015));
    MUX2_X1 U_MUX2_X1_0016 (.A(n0015), .B(n0013), .S(n0004), .Y(n0016));
    MUX2_X1 U_MUX2_X1_0017 (.A(n0016), .B(n0014), .S(n0006), .Y(n0017));
    MUX2_X1 U_MUX2_X1_0018 (.A(1'b0), .B(1'b0), .S(start), .Y(n0018));
    MUX2_X1 U_MUX2_X1_0019 (.A(1'b0), .B(1'b1), .S(n0011), .Y(n0019));
    MUX2_X1 U_MUX2_X1_0020 (.A(1'b0), .B(1'b1), .S(start), .Y(n0020));
    MUX2_X1 U_MUX2_X1_0021 (.A(1'b0), .B(n0018), .S(n0002), .Y(n0021));
    MUX2_X1 U_MUX2_X1_0022 (.A(n0021), .B(n0019), .S(n0004), .Y(n0022));
    MUX2_X1 U_MUX2_X1_0023 (.A(n0022), .B(n0020), .S(n0006), .Y(n0023));
    XOR2_X1 U_XOR2_X1_0024 (.A(count[0]), .B(1'b1), .Y(n0024));
    XOR2_X1 U_XOR2_X1_0025 (.A(n0024), .B(1'b0), .Y(n0025));
    AND2_X1 U_AND2_X1_0026 (.A(count[0]), .B(1'b1), .Y(n0026));
    AND2_X1 U_AND2_X1_0027 (.A(1'b0), .B(n0024), .Y(n0027));
    OR2_X1 U_OR2_X1_0028 (.A(n0026), .B(n0027), .Y(n0028));
    XOR2_X1 U_XOR2_X1_0029 (.A(count[1]), .B(1'b0), .Y(n0029));
    XOR2_X1 U_XOR2_X1_0030 (.A(n0029), .B(n0028), .Y(n0030));
    AND2_X1 U_AND2_X1_0031 (.A(count[1]), .B(1'b0), .Y(n0031));
    AND2_X1 U_AND2_X1_0032 (.A(n0028), .B(n0029), .Y(n0032));
    OR2_X1 U_OR2_X1_0033 (.A(n0031), .B(n0032), .Y(n0033));
    XOR2_X1 U_XOR2_X1_0034 (.A(count[2]), .B(1'b0), .Y(n0034));
    XOR2_X1 U_XOR2_X1_0035 (.A(n0034), .B(n0033), .Y(n0035));
    AND2_X1 U_AND2_X1_0036 (.A(count[2]), .B(1'b0), .Y(n0036));
    AND2_X1 U_AND2_X1_0037 (.A(n0033), .B(n0034), .Y(n0037));
    OR2_X1 U_OR2_X1_0038 (.A(n0036), .B(n0037), .Y(n0038));
    XOR2_X1 U_XOR2_X1_0039 (.A(count[3]), .B(1'b0), .Y(n0039));
    XOR2_X1 U_XOR2_X1_0040 (.A(n0039), .B(n0038), .Y(n0040));
    AND2_X1 U_AND2_X1_0041 (.A(count[3]), .B(1'b0), .Y(n0041));
    AND2_X1 U_AND2_X1_0042 (.A(n0038), .B(n0039), .Y(n0042));
    OR2_X1 U_OR2_X1_0043 (.A(n0041), .B(n0042), .Y(n0043));
    AND2_X1 U_AND2_X1_0044 (.A(n0002), .B(start), .Y(n0044));
    MUX2_X1 U_MUX2_X1_0045 (.A(count[0]), .B(n0025), .S(n0004), .Y(n0045));
    MUX2_X1 U_MUX2_X1_0046 (.A(n0045), .B(1'b0), .S(n0044), .Y(n0046));
    DFFR_X1 U_DFFR_0000 (.D(n0046), .CK(clk), .RN(rst_n), .Q(count[0]));
    MUX2_X1 U_MUX2_X1_0048 (.A(count[1]), .B(n0030), .S(n0004), .Y(n0047));
    MUX2_X1 U_MUX2_X1_0049 (.A(n0047), .B(1'b0), .S(n0044), .Y(n0048));
    DFFR_X1 U_DFFR_0001 (.D(n0048), .CK(clk), .RN(rst_n), .Q(count[1]));
    MUX2_X1 U_MUX2_X1_0051 (.A(count[2]), .B(n0035), .S(n0004), .Y(n0049));
    MUX2_X1 U_MUX2_X1_0052 (.A(n0049), .B(1'b0), .S(n0044), .Y(n0050));
    DFFR_X1 U_DFFR_0002 (.D(n0050), .CK(clk), .RN(rst_n), .Q(count[2]));
    MUX2_X1 U_MUX2_X1_0054 (.A(count[3]), .B(n0040), .S(n0004), .Y(n0051));
    MUX2_X1 U_MUX2_X1_0055 (.A(n0051), .B(1'b0), .S(n0044), .Y(n0052));
    DFFR_X1 U_DFFR_0003 (.D(n0052), .CK(clk), .RN(rst_n), .Q(count[3]));
    DFFR_X1 U_DFFR_0004 (.D(n0017), .CK(clk), .RN(rst_n), .Q(state_dbg[0]));
    DFFR_X1 U_DFFR_0005 (.D(n0023), .CK(clk), .RN(rst_n), .Q(state_dbg[1]));
    DFFR_X1 U_DFFR_0006 (.D(n0006), .CK(clk), .RN(rst_n), .Q(done));
endmodule
