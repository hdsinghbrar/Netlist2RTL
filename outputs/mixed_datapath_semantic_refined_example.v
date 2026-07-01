// Example of the kind of semantic RTL an LLM/refinement stage can produce
// from the direct recovered RTL + IR. This is provided as a human-readable
// target style; equivalence checking is still required for sign-off.
module mixed_datapath_semantic_refined_example (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        start,
    input  wire [1:0]  mode,
    input  wire [7:0]  data_in,
    input  wire [7:0]  key,
    output reg  [7:0]  digest,
    output reg         done,
    output wire [2:0]  state_dbg
);
    localparam IDLE = 3'd0;
    localparam LOAD = 3'd1;
    localparam MIX  = 3'd2;
    localparam DONE = 3'd3;

    reg [2:0]  state;
    reg [7:0]  acc;
    reg [3:0]  cnt;
    reg [7:0]  lfsr;
    reg [15:0] scr;

    assign state_dbg = state;

    wire cnt_is_9 = (cnt == 4'd9);
    wire lfsr_feedback = lfsr[7] ^ lfsr[5] ^ data_in[0] ^ key[0];
    wire scr_feedback  = scr[15] ^ scr[13] ^ scr[12] ^ scr[10] ^ acc[0] ^ data_in[7];

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state  <= IDLE;
            acc    <= 8'h00;
            cnt    <= 4'h0;
            lfsr   <= 8'h00;
            scr    <= 16'h0000;
            digest <= 8'h00;
            done   <= 1'b0;
        end else begin
            done <= (state == DONE);
            case (state)
                IDLE: begin
                    if (start)
                        state <= LOAD;
                end
                LOAD: begin
                    state <= MIX;
                    acc   <= data_in ^ key;
                    cnt   <= 4'h0;
                end
                MIX: begin
                    case (mode)
                        2'b00: acc <= acc + (lfsr ^ data_in);
                        2'b01: acc <= (acc ^ key) + {4'b0000, cnt};
                        2'b10: acc <= {acc[6:0], acc[7]} ^ data_in;
                        2'b11: acc <= acc + key + lfsr;
                    endcase
                    cnt  <= cnt + 4'd1;
                    lfsr <= {lfsr[6:0], lfsr_feedback};
                    scr  <= {scr[14:0], scr_feedback};
                    if (cnt_is_9) begin
                        digest <= acc ^ scr[7:0] ^ scr[15:8];
                        state  <= DONE;
                    end
                end
                DONE: begin
                    if (!start)
                        state <= IDLE;
                end
                default: state <= IDLE;
            endcase
        end
    end
endmodule
