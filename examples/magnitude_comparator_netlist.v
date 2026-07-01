module magnitude_comparator (
    A_gt_B,
    A_lt_B,
    A_eq_B,
    A,
    B
);
    input [3:0] A;
    input [3:0] B;
    output A_gt_B;
    output A_lt_B;
    output A_eq_B;

    wire n60, n61, n62, n50, n63, n51, n64, n52, n65, n40, n53;
    wire n41, n54, n42, n55, n43, n56, n44, n57, n45, n58, n46;
    wire n59, n47, n48, n49, n38, n39;

    AND2_X1 U7  (.A(n48),  .B(n49), .Y(n38));
    AND2_X1 U8  (.A(n51),  .B(n52), .Y(n50));
    AND2_X1 U9  (.A(n54),  .B(n55), .Y(n53));
    INV_X1  U30 (.A(A[2]), .Y(n62));
    INV_X1  U31 (.A(A[1]), .Y(n59));
    INV_X1  U32 (.A(A[0]), .Y(n60));
    NAND2_X1 U20 (.A(B[2]), .B(n62), .Y(n45));
    NAND2_X1 U21 (.A(n61),  .B(n45), .Y(n63));
    NAND2_X1 U22 (.A(n63),  .B(n42), .Y(n41));
    AND2_X1 U10 (.A(n55),  .B(n52), .Y(n47));
    OR2_X1  U23 (.A(n60),  .B(B[0]), .Y(n57));
    AND2_X1 U11 (.A(n56),  .B(n57), .Y(n49));
    NAND2_X1 U24 (.A(n57),  .B(n52), .Y(n54));
    AND2_X1 U12 (.A(n40),  .B(n42), .Y(n48));
    NAND2_X1 U25 (.A(n53),  .B(n44), .Y(n64));
    OR2_X1  U13 (.A(n58),  .B(B[3]), .Y(n42));
    OR2_X1  U26 (.A(n62),  .B(B[2]), .Y(n46));
    NAND2_X1 U14 (.A(B[3]), .B(n58), .Y(n40));
    NAND2_X1 U27 (.A(n64),  .B(n46), .Y(n65));
    NAND2_X1 U15 (.A(B[1]), .B(n59), .Y(n55));
    NAND2_X1 U28 (.A(n65),  .B(n40), .Y(n43));
    OR2_X1  U16 (.A(n59),  .B(B[1]), .Y(n52));
    INV_X1  U29 (.A(A[3]), .Y(n58));
    NAND2_X1 U17 (.A(B[0]), .B(n60), .Y(n56));
    NAND2_X1 U18 (.A(n56),  .B(n55), .Y(n51));
    NAND2_X1 U19 (.A(n50),  .B(n44), .Y(n61));
    AND2_X1 U2  (.A(n38),  .B(n39), .Y(A_eq_B));
    NAND2_X1 U3  (.A(n40),  .B(n41), .Y(A_lt_B));
    NAND2_X1 U4  (.A(n42),  .B(n43), .Y(A_gt_B));
    AND2_X1 U5  (.A(n45),  .B(n46), .Y(n44));
    AND2_X1 U6  (.A(n47),  .B(n44), .Y(n39));
endmodule
