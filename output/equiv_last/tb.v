`timescale 1ns/1ps
module tb;
    reg clk;
    reg rst_n;
    reg en;
    wire [1:0] count_ref;
    wire [1:0] count_dut;

    ref_model u_ref (.clk(clk), .rst_n(rst_n), .en(en), .count(count_ref));
    dut_model u_dut (.clk(clk), .rst_n(rst_n), .en(en), .count(count_dut));

    integer cycle;
    initial cycle = 0;
    initial clk = 1'b0;
    always #5 clk = ~clk;

    initial begin
        $display("SIM_EQUIV seed=1 cycles=100");
        rst_n = 1'b0;
        en = 1'd0;
        repeat (3) @(posedge clk);
        rst_n = 1'b1;
    end

    always @(negedge clk) begin
        if (rst_n == 1'b1) begin
            en <= $random;
        end
    end

    always @(posedge clk) begin
        if (rst_n == 1'b1) begin
            #1;
            if (count_ref !== count_dut) begin
                $display("MISMATCH cycle=%0d output=count ref=%b dut=%b", cycle, count_ref, count_dut);
                $finish;
            end
            cycle = cycle + 1;
            if (cycle >= 100) begin
                $display("PASS: compared %0d cycles", cycle);
                $finish;
            end
        end
    end
endmodule
