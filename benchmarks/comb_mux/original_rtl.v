module comb_mux_original (
    input  wire [3:0] a,
    input  wire [3:0] b,
    input  wire       sel,
    input  wire       invert,
    output wire [3:0] y,
    output wire       parity
);
    wire [3:0] muxed = sel ? b : a;
    assign y = invert ? ~muxed : muxed;
    assign parity = ^y;
endmodule
