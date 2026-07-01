module fsm_counter_original (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       start,
    output reg  [3:0] count,
    output reg        done,
    output wire [1:0] state_dbg
);
    localparam IDLE = 2'd0, RUN = 2'd1, DONE = 2'd2;
    reg [1:0] state;
    assign state_dbg = state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= IDLE;
            count <= 4'd0;
            done  <= 1'b0;
        end else begin
            done <= (state == DONE);
            case (state)
                IDLE: begin
                    count <= 4'd0;
                    if (start) state <= RUN;
                end
                RUN: begin
                    count <= count + 4'd1;
                    if (count == 4'd9) state <= DONE;
                end
                DONE: begin
                    if (!start) state <= IDLE;
                end
                default: state <= IDLE;
            endcase
        end
    end
endmodule
