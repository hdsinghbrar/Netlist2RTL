module adder_array_top #(
    parameter N       = 32,
    parameter N_UNITS = 32
)(
    input  wire             clk,
    input  wire             reset,
    input  wire [N-1:0]     a_in,
    input  wire [N-1:0]     b_in,
    output reg  [N-1:0]     result
);

    // Stage 1: registered inputs with simple XOR offset per unit
    reg [N-1:0] a_reg [0:N_UNITS-1];
    reg [N-1:0] b_reg [0:N_UNITS-1];

    genvar j;
    generate
        for (j = 0; j < N_UNITS; j = j + 1) begin : input_regs
            always @(posedge clk or posedge reset) begin
                if (reset) begin
                    a_reg[j] <= {N{1'b0}};
                    b_reg[j] <= {N{1'b0}};
                end else begin
                    a_reg[j] <= a_in ^ {{(N-8){1'b0}}, j[7:0]};
                    b_reg[j] <= b_in ^ {{(N-8){1'b0}}, j[7:0] + 8'd3};
                end
            end
        end
    endgenerate

    // Stage 2: 32 ripple adder instances
    wire [N-1:0] adder_sum  [0:N_UNITS-1];
    wire         adder_cout [0:N_UNITS-1];

    generate
        for (j = 0; j < N_UNITS; j = j + 1) begin : adder_array
            ripple_adder #(.N(N)) u_adder (
                .a    (a_reg[j]),
                .b    (b_reg[j]),
                .cin  (1'b0),
                .sum  (adder_sum[j]),
                .cout (adder_cout[j])
            );
        end
    endgenerate

    // Stage 3: registered adder outputs
    reg [N-1:0] sum_reg [0:N_UNITS-1];

    generate
        for (j = 0; j < N_UNITS; j = j + 1) begin : output_regs
            always @(posedge clk or posedge reset) begin
                if (reset)
                    sum_reg[j] <= {N{1'b0}};
                else
                    sum_reg[j] <= adder_sum[j];
            end
        end
    endgenerate

    // Stage 4: XOR accumulator chain
    reg [N-1:0] xor_tree [0:N_UNITS-1];

    generate
        for (j = 0; j < N_UNITS; j = j + 1) begin : xor_stage
            always @(posedge clk or posedge reset) begin
                if (reset) begin
                    xor_tree[j] <= {N{1'b0}};
                end else if (j == 0) begin
                    xor_tree[j] <= sum_reg[j];
                end else begin
                    xor_tree[j] <= xor_tree[j-1] ^ sum_reg[j];
                end
            end
        end
    endgenerate

    // Final output
    always @(posedge clk or posedge reset) begin
        if (reset)
            result <= {N{1'b0}};
        else
            result <= xor_tree[N_UNITS-1];
    end

endmodule
