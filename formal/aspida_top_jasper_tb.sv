module aspida_top_jasper_tb (
    input  logic        reset_DLX_d_PAD,
    input  logic        reset_DLX_c_PAD,
    input  logic        sync_async_PAD,
    input  logic        INT_PAD,
    input  logic        test_si_DLX_PAD,
    input  logic        test_se_PAD,
    input  logic        global_g1_PAD,
    input  logic        global_g2_PAD,
    input  logic        memory_load_enable_PAD,
    input  logic        scan_in_PAD,
    input  logic        shift_clk_PAD,
    input  logic        read_PAD,
    input  logic        inst_ram_load_PAD,
    input  logic        del_scan_en_PAD,
    input  logic        del_scan_in_PAD,
    input  logic        ei_c_req_PAD,
    input  logic        ei_c_we_PAD,
    input  logic [10:0] ei_c_addr_PAD,
    input  logic        ei_r_ack_PAD,
    input  logic [4:0]  r_BC_PAD,
    input  logic        c_BC_ack_PAD,
    input  logic        wish_clk_PAD,
    input  logic        wish_ack_i_PAD
);
    wire        CLI_PAD;
    wire        test_so_DLX_PAD;
    wire        scan_out_PAD;
    wire        ei_c_ack_PAD;
    wire        ei_r_req_PAD;
    tri  [7:0]  ei_data_inout_PAD;
    wire        r_BC_ack_PAD;
    wire [4:0]  c_BC_PAD;
    wire        wish_we_o_PAD;
    wire        wish_stb_cyc_o_PAD;
    wire [11:0] wish_adr_o_PAD;
    tri  [31:0] wish_dat_io_PAD;

    recovered_ASPIDA_top dut (
        .reset_DLX_d_PAD(reset_DLX_d_PAD),
        .reset_DLX_c_PAD(reset_DLX_c_PAD),
        .sync_async_PAD(sync_async_PAD),
        .INT_PAD(INT_PAD),
        .CLI_PAD(CLI_PAD),
        .test_si_DLX_PAD(test_si_DLX_PAD),
        .test_so_DLX_PAD(test_so_DLX_PAD),
        .test_se_PAD(test_se_PAD),
        .global_g1_PAD(global_g1_PAD),
        .global_g2_PAD(global_g2_PAD),
        .memory_load_enable_PAD(memory_load_enable_PAD),
        .scan_in_PAD(scan_in_PAD),
        .scan_out_PAD(scan_out_PAD),
        .shift_clk_PAD(shift_clk_PAD),
        .read_PAD(read_PAD),
        .inst_ram_load_PAD(inst_ram_load_PAD),
        .del_scan_en_PAD(del_scan_en_PAD),
        .del_scan_in_PAD(del_scan_in_PAD),
        .ei_c_req_PAD(ei_c_req_PAD),
        .ei_c_ack_PAD(ei_c_ack_PAD),
        .ei_c_we_PAD(ei_c_we_PAD),
        .ei_c_addr_PAD(ei_c_addr_PAD),
        .ei_r_req_PAD(ei_r_req_PAD),
        .ei_r_ack_PAD(ei_r_ack_PAD),
        .ei_data_inout_PAD(ei_data_inout_PAD),
        .r_BC_PAD(r_BC_PAD),
        .r_BC_ack_PAD(r_BC_ack_PAD),
        .c_BC_PAD(c_BC_PAD),
        .c_BC_ack_PAD(c_BC_ack_PAD),
        .wish_clk_PAD(wish_clk_PAD),
        .wish_ack_i_PAD(wish_ack_i_PAD),
        .wish_we_o_PAD(wish_we_o_PAD),
        .wish_stb_cyc_o_PAD(wish_stb_cyc_o_PAD),
        .wish_adr_o_PAD(wish_adr_o_PAD),
        .wish_dat_io_PAD(wish_dat_io_PAD)
    );
endmodule

module aspida_top_partial_sva (
    input logic        im_clk,
    input logic        im_rst_n,
    input logic [3:0]  im_c_sel,
    input logic [2:0]  im_c_ts,
    input logic        im_c_mult,
    input logic [3:0]  im_c_sel_latched,
    input logic [2:0]  im_c_ts_latched,
    input logic        im_c_mult_latched,

    input logic        dm_clk,
    input logic        dm_rst_n,
    input logic [3:0]  dm_c_sel,
    input logic [2:0]  dm_c_ts,
    input logic        dm_c_mult,
    input logic [3:0]  dm_c_sel_latched,
    input logic [2:0]  dm_c_ts_latched,
    input logic        dm_c_mult_latched,

    input logic        shift_clk,
    input logic        reset_DLX_d,
    input logic        reset_DLX_d_ff1_shift
);
    // This checker targets the currently recovered ASPIDA_top partial RTL.
    // It proves recovered register-transfer behavior for the FFs that the tool
    // identified. Full ASPIDA functional equivalence still requires recovering
    // the remaining unmapped hierarchy/cells reported in aspida_top_ir.json.

    assume_im_reset_held_high: assume property (@(posedge im_clk) im_rst_n);
    assume_dm_reset_held_high: assume property (@(posedge dm_clk) dm_rst_n);
    assume_no_im_async_reset_drop: assume property (@(negedge im_rst_n) 1'b0);
    assume_no_dm_async_reset_drop: assume property (@(negedge dm_rst_n) 1'b0);

    assert_im_latched_bus_capture: assert property (@(posedge im_clk)
        im_rst_n |=> (
            im_c_sel_latched == $past(im_c_sel) &&
            im_c_ts_latched == $past(im_c_ts) &&
            im_c_mult_latched == $past(im_c_mult)
        )
    );

    assert_dm_latched_bus_capture: assert property (@(posedge dm_clk)
        dm_rst_n |=> (
            dm_c_sel_latched == $past(dm_c_sel) &&
            dm_c_ts_latched == $past(dm_c_ts) &&
            dm_c_mult_latched == $past(dm_c_mult)
        )
    );

    assert_shift_ff_capture: assert property (@(posedge shift_clk)
        1'b1 |=> reset_DLX_d_ff1_shift == $past(reset_DLX_d)
    );

    cover_im_activity: cover property (@(posedge im_clk)
        im_c_sel_latched != 4'b0000
    );

    cover_dm_activity: cover property (@(posedge dm_clk)
        dm_c_sel_latched != 4'b0000
    );
endmodule

bind recovered_ASPIDA_top aspida_top_partial_sva u_aspida_partial_sva (
    .im_clk(FE_OFN906_im_c_req),
    .im_rst_n(FE_OFN899_nrst),
    .im_c_sel(im_c_sel),
    .im_c_ts(im_c_ts),
    .im_c_mult(im_c_mult),
    .im_c_sel_latched(im_c_sel_latched),
    .im_c_ts_latched(im_c_ts_latched),
    .im_c_mult_latched(im_c_mult_latched),

    .dm_clk(dm_c_req),
    .dm_rst_n(FE_OFN900_nrst),
    .dm_c_sel(dm_c_sel),
    .dm_c_ts(dm_c_ts),
    .dm_c_mult(dm_c_mult),
    .dm_c_sel_latched(dm_c_sel_latched),
    .dm_c_ts_latched(dm_c_ts_latched),
    .dm_c_mult_latched(dm_c_mult_latched),

    .shift_clk(shift_clk__Exclude_0_NET),
    .reset_DLX_d(reset_DLX_d),
    .reset_DLX_d_ff1_shift(reset_DLX_d_ff1_shift)
);
