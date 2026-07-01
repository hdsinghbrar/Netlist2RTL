You are assisting with gate-level-netlist reverse engineering.

Task: rewrite the direct recovered RTL into cleaner, human-readable RTL while preserving cycle-accurate behavior.

Rules:
1. Do not invent new input/output ports.
2. Preserve reset polarity/style exactly as shown.
3. You may group bit-level registers into vectors if the IR shows a register group.
4. You may introduce localparams for decoded FSM states only when state encodings are evident.
5. Do not remove rare conditions.
6. Return only Verilog RTL.
7. The result must be checked against the original netlist with equivalence checking.

Recovered IR summary:
{
  "source_module": "mixed_datapath_netlist",
  "ports": [
    "clk",
    "rst_n",
    "start",
    "mode",
    "data_in",
    "key",
    "digest",
    "done",
    "state_dbg"
  ],
  "register_groups": [
    {
      "name": "acc",
      "width": 8,
      "range": [
        7,
        0
      ]
    },
    {
      "name": "cnt",
      "width": 4,
      "range": [
        3,
        0
      ]
    },
    {
      "name": "digest",
      "width": 8,
      "range": [
        7,
        0
      ]
    },
    {
      "name": "done",
      "width": 1,
      "bits": [
        "done"
      ]
    },
    {
      "name": "lfsr",
      "width": 8,
      "range": [
        7,
        0
      ]
    },
    {
      "name": "scr",
      "width": 16,
      "range": [
        15,
        0
      ]
    },
    {
      "name": "state",
      "width": 3,
      "range": [
        2,
        0
      ]
    }
  ],
  "flipflops": [
    {
      "q": "acc[0]",
      "d_net": "n0260",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[0] ^ key[0] ^ lfsr[0] : acc[7] ^ data_in[0] : mode[0] ? acc[0] ^ key[0] ^ cnt[0] : acc[0] ^ (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[0] ^ key[0] : acc[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0000"
    },
    {
      "q": "acc[1]",
      "d_net": "n0262",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1] ^ (acc[0] ^ key[0]) & lfsr[0] : acc[0] ^ data_in[1] : mode[0] ? acc[1] ^ key[1] ^ cnt[1] ^ (acc[0] ^ key[0]) & cnt[0] : acc[1] ^ (lfsr[1] ^ data_in[1]) ^ acc[0] & (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[1] ^ key[1] : acc[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0001"
    },
    {
      "q": "acc[2]",
      "d_net": "n0264",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2] ^ ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) : acc[1] ^ data_in[2] : mode[0] ? acc[2] ^ key[2] ^ cnt[2] ^ ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) : acc[2] ^ (lfsr[2] ^ data_in[2]) ^ (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) : state[0] & ~state[1] & ~state[2] ? data_in[2] ^ key[2] : acc[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0002"
    },
    {
      "q": "acc[3]",
      "d_net": "n0266",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3] ^ ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) : acc[2] ^ data_in[3] : mode[0] ? acc[3] ^ key[3] ^ cnt[3] ^ ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) : acc[3] ^ (lfsr[3] ^ data_in[3]) ^ (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) : state[0] & ~state[1] & ~state[2] ? data_in[3] ^ key[3] : acc[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0003"
    },
    {
      "q": "acc[4]",
      "d_net": "n0268",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4] ^ ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) : acc[3] ^ data_in[4] : mode[0] ? acc[4] ^ key[4] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) : acc[4] ^ (lfsr[4] ^ data_in[4]) ^ (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) : state[0] & ~state[1] & ~state[2] ? data_in[4] ^ key[4] : acc[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0004"
    },
    {
      "q": "acc[5]",
      "d_net": "n0270",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5] ^ ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) : acc[4] ^ data_in[5] : mode[0] ? acc[5] ^ key[5] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4]) : acc[5] ^ (lfsr[5] ^ data_in[5]) ^ (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) : state[0] & ~state[1] & ~state[2] ? data_in[5] ^ key[5] : acc[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0005"
    },
    {
      "q": "acc[6]",
      "d_net": "n0272",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6] ^ ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) : acc[5] ^ data_in[6] : mode[0] ? acc[6] ^ key[6] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4]) & (acc[5] ^ key[5]) : acc[6] ^ (lfsr[6] ^ data_in[6]) ^ (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) : state[0] & ~state[1] & ~state[2] ? data_in[6] ^ key[6] : acc[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0006"
    },
    {
      "q": "acc[7]",
      "d_net": "n0274",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7] ^ ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) : acc[6] ^ data_in[7] : mode[0] ? acc[7] ^ key[7] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4]) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) : acc[7] ^ (lfsr[7] ^ data_in[7]) ^ (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) : state[0] & ~state[1] & ~state[2] ? data_in[7] ^ key[7] : acc[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0007"
    },
    {
      "q": "cnt[0]",
      "d_net": "n0296",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? ~cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0008"
    },
    {
      "q": "cnt[1]",
      "d_net": "n0298",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[1] ^ cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0009"
    },
    {
      "q": "cnt[2]",
      "d_net": "n0300",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[2] ^ cnt[0] & cnt[1] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0010"
    },
    {
      "q": "cnt[3]",
      "d_net": "n0302",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[3] ^ cnt[0] & cnt[1] & cnt[2] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0011"
    },
    {
      "q": "digest[0]",
      "d_net": "n0338",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[0] ^ scr[0] ^ scr[8] : digest[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0036"
    },
    {
      "q": "digest[1]",
      "d_net": "n0341",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[1] ^ scr[1] ^ scr[9] : digest[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0037"
    },
    {
      "q": "digest[2]",
      "d_net": "n0344",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[2] ^ scr[2] ^ scr[10] : digest[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0038"
    },
    {
      "q": "digest[3]",
      "d_net": "n0347",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[3] ^ scr[3] ^ scr[11] : digest[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0039"
    },
    {
      "q": "digest[4]",
      "d_net": "n0350",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[4] ^ scr[4] ^ scr[12] : digest[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0040"
    },
    {
      "q": "digest[5]",
      "d_net": "n0353",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[5] ^ scr[5] ^ scr[13] : digest[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0041"
    },
    {
      "q": "digest[6]",
      "d_net": "n0356",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[6] ^ scr[6] ^ scr[14] : digest[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0042"
    },
    {
      "q": "digest[7]",
      "d_net": "n0359",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[7] ^ scr[7] ^ scr[15] : digest[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0043"
    },
    {
      "q": "done",
      "d_net": "n0015",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "state[0] & state[1] & ~state[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0044"
    },
    {
      "q": "lfsr[0]",
      "d_net": "n0311",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[7] ^ lfsr[5] ^ data_in[0] ^ key[0] : lfsr[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0012"
    },
    {
      "q": "lfsr[1]",
      "d_net": "n0312",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[0] : lfsr[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0013"
    },
    {
      "q": "lfsr[2]",
      "d_net": "n0313",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[1] : lfsr[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0014"
    },
    {
      "q": "lfsr[3]",
      "d_net": "n0314",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[2] : lfsr[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0015"
    },
    {
      "q": "lfsr[4]",
      "d_net": "n0315",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[3] : lfsr[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0016"
    },
    {
      "q": "lfsr[5]",
      "d_net": "n0316",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[4] : lfsr[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0017"
    },
    {
      "q": "lfsr[6]",
      "d_net": "n0317",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[5] : lfsr[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0018"
    },
    {
      "q": "lfsr[7]",
      "d_net": "n0318",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[6] : lfsr[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0019"
    },
    {
      "q": "scr[0]",
      "d_net": "n0319",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[15] ^ scr[13] ^ scr[12] ^ scr[10] ^ acc[0] ^ data_in[7] : scr[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0020"
    },
    {
      "q": "scr[10]",
      "d_net": "n0329",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[9] : scr[10]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0030"
    },
    {
      "q": "scr[11]",
      "d_net": "n0330",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[10] : scr[11]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0031"
    },
    {
      "q": "scr[12]",
      "d_net": "n0331",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[11] : scr[12]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0032"
    },
    {
      "q": "scr[13]",
      "d_net": "n0332",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[12] : scr[13]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0033"
    },
    {
      "q": "scr[14]",
      "d_net": "n0333",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[13] : scr[14]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0034"
    },
    {
      "q": "scr[15]",
      "d_net": "n0334",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[14] : scr[15]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0035"
    },
    {
      "q": "scr[1]",
      "d_net": "n0320",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[0] : scr[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0021"
    },
    {
      "q": "scr[2]",
      "d_net": "n0321",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[1] : scr[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0022"
    },
    {
      "q": "scr[3]",
      "d_net": "n0322",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[2] : scr[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0023"
    },
    {
      "q": "scr[4]",
      "d_net": "n0323",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[3] : scr[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0024"
    },
    {
      "q": "scr[5]",
      "d_net": "n0324",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[4] : scr[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0025"
    },
    {
      "q": "scr[6]",
      "d_net": "n0325",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[5] : scr[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0026"
    },
    {
      "q": "scr[7]",
      "d_net": "n0326",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[6] : scr[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0027"
    },
    {
      "q": "scr[8]",
      "d_net": "n0327",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[7] : scr[8]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0028"
    },
    {
      "q": "scr[9]",
      "d_net": "n0328",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[8] : scr[9]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0029"
    },
    {
      "q": "state[0]",
      "d_net": "n0028",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3] ? 1'b1 : 1'b0 : state[0] & ~state[1] & ~state[2] ? 1'b0 : ~state[0] & ~state[1] & ~state[2] ? start ? 1'b1 : 1'b0 : 1'b0",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0045"
    },
    {
      "q": "state[1]",
      "d_net": "n0035",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? 1'b1 : state[0] & ~state[1] & ~state[2] ? 1'b1 : 1'b0",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0046"
    },
    {
      "q": "state[2]",
      "d_net": "n0042",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "1'b0",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0047"
    }
  ],
  "combinational_outputs": [
    {
      "signal": "state_dbg[0]",
      "expr": "state[0]"
    },
    {
      "signal": "state_dbg[1]",
      "expr": "state[1]"
    },
    {
      "signal": "state_dbg[2]",
      "expr": "state[2]"
    }
  ],
  "supported_cell_note": "Common INV/BUF/AND/NAND/OR/NOR/XOR/XNOR/MUX/AOI21/OAI21 and DFF variants. Extend comb_expr() for more cells."
}

Direct recovered RTL:
```verilog
// Auto-generated by netlist2rtl.py
// This is direct recovered RTL. Run equivalence checking before trusting it.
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

    reg [7:0] acc;
    reg [3:0] cnt;
    reg [7:0] lfsr;
    reg [15:0] scr;
    reg [2:0] state;

    assign state_dbg[0] = state[0];
    assign state_dbg[1] = state[1];
    assign state_dbg[2] = state[2];

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            acc[0] <= 1'b0;
            acc[1] <= 1'b0;
            acc[2] <= 1'b0;
            acc[3] <= 1'b0;
            acc[4] <= 1'b0;
            acc[5] <= 1'b0;
            acc[6] <= 1'b0;
            acc[7] <= 1'b0;
            cnt[0] <= 1'b0;
            cnt[1] <= 1'b0;
            cnt[2] <= 1'b0;
            cnt[3] <= 1'b0;
            digest[0] <= 1'b0;
            digest[1] <= 1'b0;
            digest[2] <= 1'b0;
            digest[3] <= 1'b0;
            digest[4] <= 1'b0;
            digest[5] <= 1'b0;
            digest[6] <= 1'b0;
            digest[7] <= 1'b0;
            done <= 1'b0;
            lfsr[0] <= 1'b0;
            lfsr[1] <= 1'b0;
            lfsr[2] <= 1'b0;
            lfsr[3] <= 1'b0;
            lfsr[4] <= 1'b0;
            lfsr[5] <= 1'b0;
            lfsr[6] <= 1'b0;
            lfsr[7] <= 1'b0;
            scr[0] <= 1'b0;
            scr[10] <= 1'b0;
            scr[11] <= 1'b0;
            scr[12] <= 1'b0;
            scr[13] <= 1'b0;
            scr[14] <= 1'b0;
            scr[15] <= 1'b0;
            scr[1] <= 1'b0;
            scr[2] <= 1'b0;
            scr[3] <= 1'b0;
            scr[4] <= 1'b0;
            scr[5] <= 1'b0;
            scr[6] <= 1'b0;
            scr[7] <= 1'b0;
            scr[8] <= 1'b0;
            scr[9] <= 1'b0;
            state[0] <= 1'b0;
            state[1] <= 1'b0;
            state[2] <= 1'b0;
        end else begin
            acc[0] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[0] ^ key[0] ^ lfsr[0] : acc[7] ^ data_in[0] : mode[0] ? acc[0] ^ key[0] ^ cnt[0] : acc[0] ^ (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[0] ^ key[0] : acc[0];
            acc[1] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1] ^ (acc[0] ^ key[0]) & lfsr[0] : acc[0] ^ data_in[1] : mode[0] ? acc[1] ^ key[1] ^ cnt[1] ^ (acc[0] ^ key[0]) & cnt[0] : acc[1] ^ (lfsr[1] ^ data_in[1]) ^ acc[0] & (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[1] ^ key[1] : acc[1];
            acc[2] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2] ^ ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) : acc[1] ^ data_in[2] : mode[0] ? acc[2] ^ key[2] ^ cnt[2] ^ ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) : acc[2] ^ (lfsr[2] ^ data_in[2]) ^ (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) : state[0] & ~state[1] & ~state[2] ? data_in[2] ^ key[2] : acc[2];
            acc[3] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3] ^ ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) : acc[2] ^ data_in[3] : mode[0] ? acc[3] ^ key[3] ^ cnt[3] ^ ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) : acc[3] ^ (lfsr[3] ^ data_in[3]) ^ (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) : state[0] & ~state[1] & ~state[2] ? data_in[3] ^ key[3] : acc[3];
            acc[4] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4] ^ ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) : acc[3] ^ data_in[4] : mode[0] ? acc[4] ^ key[4] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) : acc[4] ^ (lfsr[4] ^ data_in[4]) ^ (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) : state[0] & ~state[1] & ~state[2] ? data_in[4] ^ key[4] : acc[4];
            acc[5] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5] ^ ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) : acc[4] ^ data_in[5] : mode[0] ? acc[5] ^ key[5] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4]) : acc[5] ^ (lfsr[5] ^ data_in[5]) ^ (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) : state[0] & ~state[1] & ~state[2] ? data_in[5] ^ key[5] : acc[5];
            acc[6] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6] ^ ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) : acc[5] ^ data_in[6] : mode[0] ? acc[6] ^ key[6] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4]) & (acc[5] ^ key[5]) : acc[6] ^ (lfsr[6] ^ data_in[6]) ^ (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) : state[0] & ~state[1] & ~state[2] ? data_in[6] ^ key[6] : acc[6];
            acc[7] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7] ^ ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) : acc[6] ^ data_in[7] : mode[0] ? acc[7] ^ key[7] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4]) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) : acc[7] ^ (lfsr[7] ^ data_in[7]) ^ (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) : state[0] & ~state[1] & ~state[2] ? data_in[7] ^ key[7] : acc[7];
            cnt[0] <= ~state[0] & state[1] & ~state[2] ? ~cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[0];
            cnt[1] <= ~state[0] & state[1] & ~state[2] ? cnt[1] ^ cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[1];
            cnt[2] <= ~state[0] & state[1] & ~state[2] ? cnt[2] ^ cnt[0] & cnt[1] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[2];
            cnt[3] <= ~state[0] & state[1] & ~state[2] ? cnt[3] ^ cnt[0] & cnt[1] & cnt[2] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[3];
            digest[0] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[0] ^ scr[0] ^ scr[8] : digest[0];
            digest[1] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[1] ^ scr[1] ^ scr[9] : digest[1];
            digest[2] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[2] ^ scr[2] ^ scr[10] : digest[2];
            digest[3] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[3] ^ scr[3] ^ scr[11] : digest[3];
            digest[4] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[4] ^ scr[4] ^ scr[12] : digest[4];
            digest[5] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[5] ^ scr[5] ^ scr[13] : digest[5];
            digest[6] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[6] ^ scr[6] ^ scr[14] : digest[6];
            digest[7] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3]) ? acc[7] ^ scr[7] ^ scr[15] : digest[7];
            done <= state[0] & state[1] & ~state[2];
            lfsr[0] <= ~state[0] & state[1] & ~state[2] ? lfsr[7] ^ lfsr[5] ^ data_in[0] ^ key[0] : lfsr[0];
            lfsr[1] <= ~state[0] & state[1] & ~state[2] ? lfsr[0] : lfsr[1];
            lfsr[2] <= ~state[0] & state[1] & ~state[2] ? lfsr[1] : lfsr[2];
            lfsr[3] <= ~state[0] & state[1] & ~state[2] ? lfsr[2] : lfsr[3];
            lfsr[4] <= ~state[0] & state[1] & ~state[2] ? lfsr[3] : lfsr[4];
            lfsr[5] <= ~state[0] & state[1] & ~state[2] ? lfsr[4] : lfsr[5];
            lfsr[6] <= ~state[0] & state[1] & ~state[2] ? lfsr[5] : lfsr[6];
            lfsr[7] <= ~state[0] & state[1] & ~state[2] ? lfsr[6] : lfsr[7];
            scr[0] <= ~state[0] & state[1] & ~state[2] ? scr[15] ^ scr[13] ^ scr[12] ^ scr[10] ^ acc[0] ^ data_in[7] : scr[0];
            scr[10] <= ~state[0] & state[1] & ~state[2] ? scr[9] : scr[10];
            scr[11] <= ~state[0] & state[1] & ~state[2] ? scr[10] : scr[11];
            scr[12] <= ~state[0] & state[1] & ~state[2] ? scr[11] : scr[12];
            scr[13] <= ~state[0] & state[1] & ~state[2] ? scr[12] : scr[13];
            scr[14] <= ~state[0] & state[1] & ~state[2] ? scr[13] : scr[14];
            scr[15] <= ~state[0] & state[1] & ~state[2] ? scr[14] : scr[15];
            scr[1] <= ~state[0] & state[1] & ~state[2] ? scr[0] : scr[1];
            scr[2] <= ~state[0] & state[1] & ~state[2] ? scr[1] : scr[2];
            scr[3] <= ~state[0] & state[1] & ~state[2] ? scr[2] : scr[3];
            scr[4] <= ~state[0] & state[1] & ~state[2] ? scr[3] : scr[4];
            scr[5] <= ~state[0] & state[1] & ~state[2] ? scr[4] : scr[5];
            scr[6] <= ~state[0] & state[1] & ~state[2] ? scr[5] : scr[6];
            scr[7] <= ~state[0] & state[1] & ~state[2] ? scr[6] : scr[7];
            scr[8] <= ~state[0] & state[1] & ~state[2] ? scr[7] : scr[8];
            scr[9] <= ~state[0] & state[1] & ~state[2] ? scr[8] : scr[9];
            state[0] <= state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? cnt[0] & ~cnt[1] & ~cnt[2] & cnt[3] ? 1'b1 : 1'b0 : state[0] & ~state[1] & ~state[2] ? 1'b0 : ~state[0] & ~state[1] & ~state[2] ? start ? 1'b1 : 1'b0 : 1'b0;
            state[1] <= state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? 1'b1 : state[0] & ~state[1] & ~state[2] ? 1'b1 : 1'b0;
            state[2] <= 1'b0;
        end
    end

endmodule

```
