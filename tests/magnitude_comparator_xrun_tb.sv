module magnitude_comparator_xrun_tb;
    logic [3:0] A;
    logic [3:0] B;
    logic A_gt_B;
    logic A_lt_B;
    logic A_eq_B;

    int a_val;
    int b_val;
    int error_count;

    recovered_magnitude_comparator dut (
        .A_gt_B(A_gt_B),
        .A_lt_B(A_lt_B),
        .A_eq_B(A_eq_B),
        .A(A),
        .B(B)
    );

    initial begin
        error_count = 0;

        for (a_val = 0; a_val < 16; a_val = a_val + 1) begin
            for (b_val = 0; b_val < 16; b_val = b_val + 1) begin
                A = a_val[3:0];
                B = b_val[3:0];
                #1;

                if (A_gt_B !== (a_val > b_val)) begin
                    $display("ERROR A=%0d B=%0d: A_gt_B=%0b expected=%0b",
                             a_val, b_val, A_gt_B, (a_val > b_val));
                    error_count++;
                end

                if (A_lt_B !== (a_val < b_val)) begin
                    $display("ERROR A=%0d B=%0d: A_lt_B=%0b expected=%0b",
                             a_val, b_val, A_lt_B, (a_val < b_val));
                    error_count++;
                end

                if (A_eq_B !== (a_val == b_val)) begin
                    $display("ERROR A=%0d B=%0d: A_eq_B=%0b expected=%0b",
                             a_val, b_val, A_eq_B, (a_val == b_val));
                    error_count++;
                end
            end
        end

        if (error_count == 0) begin
            $display("PASS: magnitude comparator matched all 256 input combinations.");
        end else begin
            $display("FAIL: magnitude comparator had %0d mismatches.", error_count);
        end

        $finish;
    end
endmodule
