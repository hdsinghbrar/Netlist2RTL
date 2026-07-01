module recovered_mixed_datapath_netlist (
input wire clk,
input wire rst_n,
input wire start,
input wire [1:0] mode,
input wire [7:0] data_in,
input wire [7:0] key,
output reg [7:0] digest,
output reg done,
output wire [2:0] state_dbg
);

localparam IDLE = 3'b000;
localparam LOAD = 3'b001;
localparam MIX  = 3'b010;
localparam DONE = 3'b011;

reg [7:0]  acc;
reg [3:0]  cnt;
reg [7:0]  lfsr;
reg [15:0] scr;
reg [2:0]  state;

wire mix_state;
wire load_state;
wire done_state;
wire terminal_cnt;

wire [7:0]  lfsr_feedback_next;
wire [15:0] scr_feedback_next;

assign state_dbg = state;

assign load_state   = (state == LOAD);
assign mix_state    = (state == MIX);
assign done_state   = (state == DONE);
assign terminal_cnt = (cnt == 4'd9);

assign lfsr_feedback_next = {
    lfsr[6:0],
    lfsr[7] ^ lfsr[5] ^ data_in[0] ^ key[0]
};

assign scr_feedback_next = {
    scr[14:0],
    scr[15] ^ scr[13] ^ scr[12] ^ scr[10] ^ acc[0] ^ data_in[7]
};

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        acc    <= 8'b00000000;
        cnt    <= 4'b0000;
        digest <= 8'b00000000;
        done   <= 1'b0;
        lfsr   <= 8'b00000000;
        scr    <= 16'b0000000000000000;
        state  <= IDLE;
    end else begin
        done <= done_state;

        case (state)
            IDLE: begin
                if (start)
                    state <= LOAD;
                else
                    state <= IDLE;
            end

            LOAD: begin
                state <= MIX;
            end

            MIX: begin
                if (terminal_cnt)
                    state <= DONE;
                else
                    state <= MIX;
            end

            DONE: begin
                if (!start)
                    state <= IDLE;
                else
                    state <= DONE;
            end

            default: begin
                state <= IDLE;
            end
        endcase

        if (load_state) begin
            acc <= data_in ^ key;
        end else if (mix_state) begin
            case (mode)
                2'b00: begin
                    acc <= acc + (lfsr ^ data_in);
                end

                2'b01: begin
                    acc <= (acc ^ key) + {4'b0000, cnt};
                end

                2'b10: begin
                    acc <= {acc[6:0], acc[7]} ^ data_in;
                end

                2'b11: begin
                    acc <= acc + key + lfsr;
                end

                default: begin
                    acc <= acc;
                end
            endcase
        end else begin
            acc <= acc;
        end

        if (load_state) begin
            cnt <= 4'b0000;
        end else if (mix_state) begin
            cnt <= cnt + 4'b0001;
        end else begin
            cnt <= cnt;
        end

        if (mix_state && terminal_cnt) begin
            digest <= acc ^ scr[7:0] ^ scr[15:8];
        end else begin
            digest <= digest;
        end

        if (mix_state) begin
            lfsr <= lfsr_feedback_next;
        end else begin
            lfsr <= lfsr;
        end

        if (mix_state) begin
            scr <= scr_feedback_next;
        end else begin
            scr <= scr;
        end
    end
end

endmodule