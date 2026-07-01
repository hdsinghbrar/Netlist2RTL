module lfsr_scrambler_original (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        en,
    input  wire [7:0]  data_in,
    input  wire [7:0]  key,
    output reg  [7:0]  lfsr_out,
    output reg  [15:0] scr_out,
    output wire [7:0]  mix_out
);
    wire lfsr_feedback = lfsr_out[7] ^ lfsr_out[5] ^ data_in[0] ^ key[0];
    wire scr_feedback  = scr_out[15] ^ scr_out[13] ^ scr_out[12] ^ scr_out[10] ^ data_in[7] ^ key[3] ^ lfsr_out[0];
    assign mix_out = lfsr_out ^ scr_out[7:0] ^ key;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            lfsr_out <= 8'h00;
            scr_out  <= 16'h0000;
        end else if (en) begin
            lfsr_out <= {lfsr_out[6:0], lfsr_feedback};
            scr_out  <= {scr_out[14:0], scr_feedback};
        end
    end
endmodule
