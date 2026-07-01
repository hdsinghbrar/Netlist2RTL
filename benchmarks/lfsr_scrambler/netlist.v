module lfsr_scrambler_netlist (
    clk,
    rst_n,
    en,
    data_in,
    key,
    lfsr_out,
    scr_out,
    mix_out
);
    input clk, rst_n, en;
    input [7:0] data_in, key;
    output [7:0] lfsr_out, mix_out;
    output [15:0] scr_out;
    wire n0000, n0001, n0002, n0003, n0004, n0005, n0006, n0007;
    wire n0008, n0009, n0010, n0011, n0012, n0013, n0014, n0015;
    wire n0016, n0017, n0018, n0019, n0020, n0021, n0022, n0023;
    wire n0024, n0025, n0026, n0027, n0028, n0029, n0030, n0031;
    wire n0032, n0033, n0034, n0035, n0036, n0037, n0038, n0039;
    wire n0040, n0041, n0042, n0043, n0044, n0045, n0046, n0047;
    wire n0048;

    XOR2_X1 U_XOR2_X1_0000 (.A(lfsr_out[7]), .B(lfsr_out[5]), .Y(n0000));
    XOR2_X1 U_XOR2_X1_0001 (.A(n0000), .B(data_in[0]), .Y(n0001));
    XOR2_X1 U_XOR2_X1_0002 (.A(n0001), .B(key[0]), .Y(n0002));
    XOR2_X1 U_XOR2_X1_0003 (.A(scr_out[15]), .B(scr_out[13]), .Y(n0003));
    XOR2_X1 U_XOR2_X1_0004 (.A(n0003), .B(scr_out[12]), .Y(n0004));
    XOR2_X1 U_XOR2_X1_0005 (.A(n0004), .B(scr_out[10]), .Y(n0005));
    XOR2_X1 U_XOR2_X1_0006 (.A(n0005), .B(data_in[7]), .Y(n0006));
    XOR2_X1 U_XOR2_X1_0007 (.A(n0006), .B(key[3]), .Y(n0007));
    XOR2_X1 U_XOR2_X1_0008 (.A(n0007), .B(lfsr_out[0]), .Y(n0008));
    MUX2_X1 U_MUX2_X1_0009 (.A(lfsr_out[0]), .B(n0002), .S(en), .Y(n0009));
    DFFR_X1 U_DFFR_0000 (.D(n0009), .CK(clk), .RN(rst_n), .Q(lfsr_out[0]));
    MUX2_X1 U_MUX2_X1_0011 (.A(lfsr_out[1]), .B(lfsr_out[0]), .S(en), .Y(n0010));
    DFFR_X1 U_DFFR_0001 (.D(n0010), .CK(clk), .RN(rst_n), .Q(lfsr_out[1]));
    MUX2_X1 U_MUX2_X1_0013 (.A(lfsr_out[2]), .B(lfsr_out[1]), .S(en), .Y(n0011));
    DFFR_X1 U_DFFR_0002 (.D(n0011), .CK(clk), .RN(rst_n), .Q(lfsr_out[2]));
    MUX2_X1 U_MUX2_X1_0015 (.A(lfsr_out[3]), .B(lfsr_out[2]), .S(en), .Y(n0012));
    DFFR_X1 U_DFFR_0003 (.D(n0012), .CK(clk), .RN(rst_n), .Q(lfsr_out[3]));
    MUX2_X1 U_MUX2_X1_0017 (.A(lfsr_out[4]), .B(lfsr_out[3]), .S(en), .Y(n0013));
    DFFR_X1 U_DFFR_0004 (.D(n0013), .CK(clk), .RN(rst_n), .Q(lfsr_out[4]));
    MUX2_X1 U_MUX2_X1_0019 (.A(lfsr_out[5]), .B(lfsr_out[4]), .S(en), .Y(n0014));
    DFFR_X1 U_DFFR_0005 (.D(n0014), .CK(clk), .RN(rst_n), .Q(lfsr_out[5]));
    MUX2_X1 U_MUX2_X1_0021 (.A(lfsr_out[6]), .B(lfsr_out[5]), .S(en), .Y(n0015));
    DFFR_X1 U_DFFR_0006 (.D(n0015), .CK(clk), .RN(rst_n), .Q(lfsr_out[6]));
    MUX2_X1 U_MUX2_X1_0023 (.A(lfsr_out[7]), .B(lfsr_out[6]), .S(en), .Y(n0016));
    DFFR_X1 U_DFFR_0007 (.D(n0016), .CK(clk), .RN(rst_n), .Q(lfsr_out[7]));
    MUX2_X1 U_MUX2_X1_0025 (.A(scr_out[0]), .B(n0008), .S(en), .Y(n0017));
    DFFR_X1 U_DFFR_0008 (.D(n0017), .CK(clk), .RN(rst_n), .Q(scr_out[0]));
    MUX2_X1 U_MUX2_X1_0027 (.A(scr_out[1]), .B(scr_out[0]), .S(en), .Y(n0018));
    DFFR_X1 U_DFFR_0009 (.D(n0018), .CK(clk), .RN(rst_n), .Q(scr_out[1]));
    MUX2_X1 U_MUX2_X1_0029 (.A(scr_out[2]), .B(scr_out[1]), .S(en), .Y(n0019));
    DFFR_X1 U_DFFR_0010 (.D(n0019), .CK(clk), .RN(rst_n), .Q(scr_out[2]));
    MUX2_X1 U_MUX2_X1_0031 (.A(scr_out[3]), .B(scr_out[2]), .S(en), .Y(n0020));
    DFFR_X1 U_DFFR_0011 (.D(n0020), .CK(clk), .RN(rst_n), .Q(scr_out[3]));
    MUX2_X1 U_MUX2_X1_0033 (.A(scr_out[4]), .B(scr_out[3]), .S(en), .Y(n0021));
    DFFR_X1 U_DFFR_0012 (.D(n0021), .CK(clk), .RN(rst_n), .Q(scr_out[4]));
    MUX2_X1 U_MUX2_X1_0035 (.A(scr_out[5]), .B(scr_out[4]), .S(en), .Y(n0022));
    DFFR_X1 U_DFFR_0013 (.D(n0022), .CK(clk), .RN(rst_n), .Q(scr_out[5]));
    MUX2_X1 U_MUX2_X1_0037 (.A(scr_out[6]), .B(scr_out[5]), .S(en), .Y(n0023));
    DFFR_X1 U_DFFR_0014 (.D(n0023), .CK(clk), .RN(rst_n), .Q(scr_out[6]));
    MUX2_X1 U_MUX2_X1_0039 (.A(scr_out[7]), .B(scr_out[6]), .S(en), .Y(n0024));
    DFFR_X1 U_DFFR_0015 (.D(n0024), .CK(clk), .RN(rst_n), .Q(scr_out[7]));
    MUX2_X1 U_MUX2_X1_0041 (.A(scr_out[8]), .B(scr_out[7]), .S(en), .Y(n0025));
    DFFR_X1 U_DFFR_0016 (.D(n0025), .CK(clk), .RN(rst_n), .Q(scr_out[8]));
    MUX2_X1 U_MUX2_X1_0043 (.A(scr_out[9]), .B(scr_out[8]), .S(en), .Y(n0026));
    DFFR_X1 U_DFFR_0017 (.D(n0026), .CK(clk), .RN(rst_n), .Q(scr_out[9]));
    MUX2_X1 U_MUX2_X1_0045 (.A(scr_out[10]), .B(scr_out[9]), .S(en), .Y(n0027));
    DFFR_X1 U_DFFR_0018 (.D(n0027), .CK(clk), .RN(rst_n), .Q(scr_out[10]));
    MUX2_X1 U_MUX2_X1_0047 (.A(scr_out[11]), .B(scr_out[10]), .S(en), .Y(n0028));
    DFFR_X1 U_DFFR_0019 (.D(n0028), .CK(clk), .RN(rst_n), .Q(scr_out[11]));
    MUX2_X1 U_MUX2_X1_0049 (.A(scr_out[12]), .B(scr_out[11]), .S(en), .Y(n0029));
    DFFR_X1 U_DFFR_0020 (.D(n0029), .CK(clk), .RN(rst_n), .Q(scr_out[12]));
    MUX2_X1 U_MUX2_X1_0051 (.A(scr_out[13]), .B(scr_out[12]), .S(en), .Y(n0030));
    DFFR_X1 U_DFFR_0021 (.D(n0030), .CK(clk), .RN(rst_n), .Q(scr_out[13]));
    MUX2_X1 U_MUX2_X1_0053 (.A(scr_out[14]), .B(scr_out[13]), .S(en), .Y(n0031));
    DFFR_X1 U_DFFR_0022 (.D(n0031), .CK(clk), .RN(rst_n), .Q(scr_out[14]));
    MUX2_X1 U_MUX2_X1_0055 (.A(scr_out[15]), .B(scr_out[14]), .S(en), .Y(n0032));
    DFFR_X1 U_DFFR_0023 (.D(n0032), .CK(clk), .RN(rst_n), .Q(scr_out[15]));
    XOR2_X1 U_XOR2_X1_0057 (.A(lfsr_out[0]), .B(scr_out[0]), .Y(n0033));
    XOR2_X1 U_XOR2_X1_0058 (.A(n0033), .B(key[0]), .Y(n0034));
    BUF_X1 U_BUF_X1_0059 (.A(n0034), .Y(mix_out[0]));
    XOR2_X1 U_XOR2_X1_0060 (.A(lfsr_out[1]), .B(scr_out[1]), .Y(n0035));
    XOR2_X1 U_XOR2_X1_0061 (.A(n0035), .B(key[1]), .Y(n0036));
    BUF_X1 U_BUF_X1_0062 (.A(n0036), .Y(mix_out[1]));
    XOR2_X1 U_XOR2_X1_0063 (.A(lfsr_out[2]), .B(scr_out[2]), .Y(n0037));
    XOR2_X1 U_XOR2_X1_0064 (.A(n0037), .B(key[2]), .Y(n0038));
    BUF_X1 U_BUF_X1_0065 (.A(n0038), .Y(mix_out[2]));
    XOR2_X1 U_XOR2_X1_0066 (.A(lfsr_out[3]), .B(scr_out[3]), .Y(n0039));
    XOR2_X1 U_XOR2_X1_0067 (.A(n0039), .B(key[3]), .Y(n0040));
    BUF_X1 U_BUF_X1_0068 (.A(n0040), .Y(mix_out[3]));
    XOR2_X1 U_XOR2_X1_0069 (.A(lfsr_out[4]), .B(scr_out[4]), .Y(n0041));
    XOR2_X1 U_XOR2_X1_0070 (.A(n0041), .B(key[4]), .Y(n0042));
    BUF_X1 U_BUF_X1_0071 (.A(n0042), .Y(mix_out[4]));
    XOR2_X1 U_XOR2_X1_0072 (.A(lfsr_out[5]), .B(scr_out[5]), .Y(n0043));
    XOR2_X1 U_XOR2_X1_0073 (.A(n0043), .B(key[5]), .Y(n0044));
    BUF_X1 U_BUF_X1_0074 (.A(n0044), .Y(mix_out[5]));
    XOR2_X1 U_XOR2_X1_0075 (.A(lfsr_out[6]), .B(scr_out[6]), .Y(n0045));
    XOR2_X1 U_XOR2_X1_0076 (.A(n0045), .B(key[6]), .Y(n0046));
    BUF_X1 U_BUF_X1_0077 (.A(n0046), .Y(mix_out[6]));
    XOR2_X1 U_XOR2_X1_0078 (.A(lfsr_out[7]), .B(scr_out[7]), .Y(n0047));
    XOR2_X1 U_XOR2_X1_0079 (.A(n0047), .B(key[7]), .Y(n0048));
    BUF_X1 U_BUF_X1_0080 (.A(n0048), .Y(mix_out[7]));
endmodule
