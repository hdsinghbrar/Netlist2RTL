module simple_counter (
    input wire clk,
    input wire rst_n,
    input wire en,
    output reg [1:0] count
);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            count <= 2'b00;
        end else if (en) begin
            count <= count + 1'b1;
        end
    end

endmodule
