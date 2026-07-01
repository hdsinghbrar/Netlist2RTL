module magnitude_comparator_jasper_tb (
    input logic [3:0] A,
    input logic [3:0] B
);
    logic A_gt_B;
    logic A_lt_B;
    logic A_eq_B;

    logic expected_gt;
    logic expected_lt;
    logic expected_eq;

    recovered_magnitude_comparator dut (
        .A_gt_B(A_gt_B),
        .A_lt_B(A_lt_B),
        .A_eq_B(A_eq_B),
        .A(A),
        .B(B)
    );

    assign expected_gt = A > B;
    assign expected_lt = A < B;
    assign expected_eq = A == B;

    always_comb begin
        assert (A_gt_B == expected_gt) else $error("A_gt_B mismatch");
        assert (A_lt_B == expected_lt) else $error("A_lt_B mismatch");
        assert (A_eq_B == expected_eq) else $error("A_eq_B mismatch");

        assert ({A_gt_B, A_lt_B, A_eq_B} == {expected_gt, expected_lt, expected_eq})
            else $error("Comparator output vector mismatch");

        assert ((A_gt_B + A_lt_B + A_eq_B) == 1)
            else $error("Comparator outputs are not one-hot");
    end
endmodule
