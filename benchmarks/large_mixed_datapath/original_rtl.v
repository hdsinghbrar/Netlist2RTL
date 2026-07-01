module large_mixed_datapath_original (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        start,
    input  wire [1:0]  mode,
    input  wire [15:0] data_in,
    input  wire [15:0] key,
    output reg  [15:0] digest,
    output reg         done,
    output wire [2:0]  state_dbg
);
    localparam IDLE = 3'd0, LOAD = 3'd1, MIX = 3'd2, DONE = 3'd3;
    reg [2:0] state;
    reg [15:0] acc, lfsr;
    reg [4:0] cnt;
    reg [31:0] scr;
    assign state_dbg = state;
    wire lfsr_feedback = lfsr[15] ^ lfsr[13] ^ lfsr[11] ^ data_in[0] ^ key[0];
    wire scr_feedback  = scr[31] ^ scr[28] ^ scr[21] ^ scr[1] ^ acc[0] ^ data_in[15] ^ key[5];
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= IDLE; acc <= 0; cnt <= 0; lfsr <= 0; scr <= 0; digest <= 0; done <= 0;
        end else begin
            done <= (state == DONE);
            case (state)
                IDLE: if (start) state <= LOAD;
                LOAD: begin state <= MIX; acc <= data_in ^ key; cnt <= 0; end
                MIX: begin
                    case (mode)
                        2'b00: acc <= acc + (lfsr ^ data_in);
                        2'b01: acc <= (acc ^ key) + {{11{1'b0}}, cnt};
                        2'b10: acc <= {acc[14:0], acc[15]} ^ data_in;
                        2'b11: acc <= acc + key + lfsr;
                    endcase
                    cnt <= cnt + 1'b1;
                    lfsr <= {lfsr[14:0], lfsr_feedback};
                    scr  <= {scr[30:0], scr_feedback};
                    if (cnt == 5'd17) begin digest <= acc ^ scr[15:0] ^ scr[31:16]; state <= DONE; end
                end
                DONE: if (!start) state <= IDLE;
                default: state <= IDLE;
            endcase
        end
    end
endmodule
