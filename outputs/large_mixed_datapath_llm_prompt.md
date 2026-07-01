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
  "source_module": "large_mixed_datapath_netlist",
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
      "width": 16,
      "range": [
        15,
        0
      ]
    },
    {
      "name": "cnt",
      "width": 5,
      "range": [
        4,
        0
      ]
    },
    {
      "name": "digest",
      "width": 16,
      "range": [
        15,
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
      "width": 16,
      "range": [
        15,
        0
      ]
    },
    {
      "name": "scr",
      "width": 32,
      "range": [
        31,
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
      "d_net": "n0478",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[0] ^ key[0] ^ lfsr[0] : acc[15] ^ data_in[0] : mode[0] ? acc[0] ^ key[0] ^ cnt[0] : acc[0] ^ (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[0] ^ key[0] : acc[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0000"
    },
    {
      "q": "acc[10]",
      "d_net": "n0498",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10] ^ ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) : acc[9] ^ data_in[10] : mode[0] ? acc[10] ^ key[10] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) : acc[10] ^ (lfsr[10] ^ data_in[10]) ^ (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) : state[0] & ~state[1] & ~state[2] ? data_in[10] ^ key[10] : acc[10]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0010"
    },
    {
      "q": "acc[11]",
      "d_net": "n0500",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11] ^ ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) : acc[10] ^ data_in[11] : mode[0] ? acc[11] ^ key[11] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) : acc[11] ^ (lfsr[11] ^ data_in[11]) ^ (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) : state[0] & ~state[1] & ~state[2] ? data_in[11] ^ key[11] : acc[11]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0011"
    },
    {
      "q": "acc[12]",
      "d_net": "n0502",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12] ^ ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) : acc[11] ^ data_in[12] : mode[0] ? acc[12] ^ key[12] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) : acc[12] ^ (lfsr[12] ^ data_in[12]) ^ (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) : state[0] & ~state[1] & ~state[2] ? data_in[12] ^ key[12] : acc[12]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0012"
    },
    {
      "q": "acc[13]",
      "d_net": "n0504",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) ^ lfsr[13] ^ ((acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11]))) & lfsr[12] | ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) & (acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12])) : acc[12] ^ data_in[13] : mode[0] ? acc[13] ^ key[13] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) & (acc[12] ^ key[12]) : acc[13] ^ (lfsr[13] ^ data_in[13]) ^ (acc[12] & (lfsr[12] ^ data_in[12]) | (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) & (acc[12] ^ (lfsr[12] ^ data_in[12]))) : state[0] & ~state[1] & ~state[2] ? data_in[13] ^ key[13] : acc[13]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0013"
    },
    {
      "q": "acc[14]",
      "d_net": "n0506",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[14] ^ key[14] ^ (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13])) ^ lfsr[14] ^ ((acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12]))) & lfsr[13] | ((acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11]))) & lfsr[12] | ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) & (acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12])) & (acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) ^ lfsr[13])) : acc[13] ^ data_in[14] : mode[0] ? acc[14] ^ key[14] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) & (acc[12] ^ key[12]) & (acc[13] ^ key[13]) : acc[14] ^ (lfsr[14] ^ data_in[14]) ^ (acc[13] & (lfsr[13] ^ data_in[13]) | (acc[12] & (lfsr[12] ^ data_in[12]) | (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) & (acc[12] ^ (lfsr[12] ^ data_in[12]))) & (acc[13] ^ (lfsr[13] ^ data_in[13]))) : state[0] & ~state[1] & ~state[2] ? data_in[14] ^ key[14] : acc[14]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0014"
    },
    {
      "q": "acc[15]",
      "d_net": "n0508",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[15] ^ key[15] ^ (acc[14] & key[14] | (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13])) & (acc[14] ^ key[14])) ^ lfsr[15] ^ ((acc[14] ^ key[14] ^ (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13]))) & lfsr[14] | ((acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12]))) & lfsr[13] | ((acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11]))) & lfsr[12] | ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) & (acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12])) & (acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) ^ lfsr[13])) & (acc[14] ^ key[14] ^ (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13])) ^ lfsr[14])) : acc[14] ^ data_in[15] : mode[0] ? acc[15] ^ key[15] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) & (acc[12] ^ key[12]) & (acc[13] ^ key[13]) & (acc[14] ^ key[14]) : acc[15] ^ (lfsr[15] ^ data_in[15]) ^ (acc[14] & (lfsr[14] ^ data_in[14]) | (acc[13] & (lfsr[13] ^ data_in[13]) | (acc[12] & (lfsr[12] ^ data_in[12]) | (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) & (acc[12] ^ (lfsr[12] ^ data_in[12]))) & (acc[13] ^ (lfsr[13] ^ data_in[13]))) & (acc[14] ^ (lfsr[14] ^ data_in[14]))) : state[0] & ~state[1] & ~state[2] ? data_in[15] ^ key[15] : acc[15]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0015"
    },
    {
      "q": "acc[1]",
      "d_net": "n0480",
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
      "d_net": "n0482",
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
      "d_net": "n0484",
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
      "d_net": "n0486",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4] ^ ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) : acc[3] ^ data_in[4] : mode[0] ? acc[4] ^ key[4] ^ cnt[4] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) : acc[4] ^ (lfsr[4] ^ data_in[4]) ^ (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) : state[0] & ~state[1] & ~state[2] ? data_in[4] ^ key[4] : acc[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0004"
    },
    {
      "q": "acc[5]",
      "d_net": "n0488",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5] ^ ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) : acc[4] ^ data_in[5] : mode[0] ? acc[5] ^ key[5] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) : acc[5] ^ (lfsr[5] ^ data_in[5]) ^ (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) : state[0] & ~state[1] & ~state[2] ? data_in[5] ^ key[5] : acc[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0005"
    },
    {
      "q": "acc[6]",
      "d_net": "n0490",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6] ^ ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) : acc[5] ^ data_in[6] : mode[0] ? acc[6] ^ key[6] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) : acc[6] ^ (lfsr[6] ^ data_in[6]) ^ (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) : state[0] & ~state[1] & ~state[2] ? data_in[6] ^ key[6] : acc[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0006"
    },
    {
      "q": "acc[7]",
      "d_net": "n0492",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7] ^ ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) : acc[6] ^ data_in[7] : mode[0] ? acc[7] ^ key[7] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) : acc[7] ^ (lfsr[7] ^ data_in[7]) ^ (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) : state[0] & ~state[1] & ~state[2] ? data_in[7] ^ key[7] : acc[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0007"
    },
    {
      "q": "acc[8]",
      "d_net": "n0494",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8] ^ ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) : acc[7] ^ data_in[8] : mode[0] ? acc[8] ^ key[8] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) : acc[8] ^ (lfsr[8] ^ data_in[8]) ^ (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) : state[0] & ~state[1] & ~state[2] ? data_in[8] ^ key[8] : acc[8]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0008"
    },
    {
      "q": "acc[9]",
      "d_net": "n0496",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9] ^ ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) : acc[8] ^ data_in[9] : mode[0] ? acc[9] ^ key[9] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) : acc[9] ^ (lfsr[9] ^ data_in[9]) ^ (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) : state[0] & ~state[1] & ~state[2] ? data_in[9] ^ key[9] : acc[9]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0009"
    },
    {
      "q": "cnt[0]",
      "d_net": "n0535",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? ~cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0016"
    },
    {
      "q": "cnt[1]",
      "d_net": "n0537",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[1] ^ cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0017"
    },
    {
      "q": "cnt[2]",
      "d_net": "n0539",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[2] ^ cnt[0] & cnt[1] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0018"
    },
    {
      "q": "cnt[3]",
      "d_net": "n0541",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[3] ^ cnt[0] & cnt[1] & cnt[2] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0019"
    },
    {
      "q": "cnt[4]",
      "d_net": "n0543",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? cnt[4] ^ cnt[0] & cnt[1] & cnt[2] & cnt[3] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0020"
    },
    {
      "q": "digest[0]",
      "d_net": "n0605",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[0] ^ scr[0] ^ scr[16] : digest[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0069"
    },
    {
      "q": "digest[10]",
      "d_net": "n0635",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[10] ^ scr[10] ^ scr[26] : digest[10]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0079"
    },
    {
      "q": "digest[11]",
      "d_net": "n0638",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[11] ^ scr[11] ^ scr[27] : digest[11]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0080"
    },
    {
      "q": "digest[12]",
      "d_net": "n0641",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[12] ^ scr[12] ^ scr[28] : digest[12]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0081"
    },
    {
      "q": "digest[13]",
      "d_net": "n0644",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[13] ^ scr[13] ^ scr[29] : digest[13]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0082"
    },
    {
      "q": "digest[14]",
      "d_net": "n0647",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[14] ^ scr[14] ^ scr[30] : digest[14]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0083"
    },
    {
      "q": "digest[15]",
      "d_net": "n0650",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[15] ^ scr[15] ^ scr[31] : digest[15]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0084"
    },
    {
      "q": "digest[1]",
      "d_net": "n0608",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[1] ^ scr[1] ^ scr[17] : digest[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0070"
    },
    {
      "q": "digest[2]",
      "d_net": "n0611",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[2] ^ scr[2] ^ scr[18] : digest[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0071"
    },
    {
      "q": "digest[3]",
      "d_net": "n0614",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[3] ^ scr[3] ^ scr[19] : digest[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0072"
    },
    {
      "q": "digest[4]",
      "d_net": "n0617",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[4] ^ scr[4] ^ scr[20] : digest[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0073"
    },
    {
      "q": "digest[5]",
      "d_net": "n0620",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[5] ^ scr[5] ^ scr[21] : digest[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0074"
    },
    {
      "q": "digest[6]",
      "d_net": "n0623",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[6] ^ scr[6] ^ scr[22] : digest[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0075"
    },
    {
      "q": "digest[7]",
      "d_net": "n0626",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[7] ^ scr[7] ^ scr[23] : digest[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0076"
    },
    {
      "q": "digest[8]",
      "d_net": "n0629",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[8] ^ scr[8] ^ scr[24] : digest[8]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0077"
    },
    {
      "q": "digest[9]",
      "d_net": "n0632",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[9] ^ scr[9] ^ scr[25] : digest[9]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0078"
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
      "instance": "U_DFFR_0085"
    },
    {
      "q": "lfsr[0]",
      "d_net": "n0554",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[15] ^ lfsr[13] ^ lfsr[11] ^ data_in[0] ^ key[0] : lfsr[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0021"
    },
    {
      "q": "lfsr[10]",
      "d_net": "n0564",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[9] : lfsr[10]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0031"
    },
    {
      "q": "lfsr[11]",
      "d_net": "n0565",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[10] : lfsr[11]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0032"
    },
    {
      "q": "lfsr[12]",
      "d_net": "n0566",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[11] : lfsr[12]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0033"
    },
    {
      "q": "lfsr[13]",
      "d_net": "n0567",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[12] : lfsr[13]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0034"
    },
    {
      "q": "lfsr[14]",
      "d_net": "n0568",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[13] : lfsr[14]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0035"
    },
    {
      "q": "lfsr[15]",
      "d_net": "n0569",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[14] : lfsr[15]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0036"
    },
    {
      "q": "lfsr[1]",
      "d_net": "n0555",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[0] : lfsr[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0022"
    },
    {
      "q": "lfsr[2]",
      "d_net": "n0556",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[1] : lfsr[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0023"
    },
    {
      "q": "lfsr[3]",
      "d_net": "n0557",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[2] : lfsr[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0024"
    },
    {
      "q": "lfsr[4]",
      "d_net": "n0558",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[3] : lfsr[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0025"
    },
    {
      "q": "lfsr[5]",
      "d_net": "n0559",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[4] : lfsr[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0026"
    },
    {
      "q": "lfsr[6]",
      "d_net": "n0560",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[5] : lfsr[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0027"
    },
    {
      "q": "lfsr[7]",
      "d_net": "n0561",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[6] : lfsr[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0028"
    },
    {
      "q": "lfsr[8]",
      "d_net": "n0562",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[7] : lfsr[8]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0029"
    },
    {
      "q": "lfsr[9]",
      "d_net": "n0563",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? lfsr[8] : lfsr[9]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0030"
    },
    {
      "q": "scr[0]",
      "d_net": "n0570",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[31] ^ scr[28] ^ scr[21] ^ scr[1] ^ acc[0] ^ data_in[15] ^ key[5] : scr[0]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0037"
    },
    {
      "q": "scr[10]",
      "d_net": "n0580",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[9] : scr[10]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0047"
    },
    {
      "q": "scr[11]",
      "d_net": "n0581",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[10] : scr[11]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0048"
    },
    {
      "q": "scr[12]",
      "d_net": "n0582",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[11] : scr[12]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0049"
    },
    {
      "q": "scr[13]",
      "d_net": "n0583",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[12] : scr[13]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0050"
    },
    {
      "q": "scr[14]",
      "d_net": "n0584",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[13] : scr[14]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0051"
    },
    {
      "q": "scr[15]",
      "d_net": "n0585",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[14] : scr[15]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0052"
    },
    {
      "q": "scr[16]",
      "d_net": "n0586",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[15] : scr[16]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0053"
    },
    {
      "q": "scr[17]",
      "d_net": "n0587",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[16] : scr[17]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0054"
    },
    {
      "q": "scr[18]",
      "d_net": "n0588",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[17] : scr[18]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0055"
    },
    {
      "q": "scr[19]",
      "d_net": "n0589",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[18] : scr[19]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0056"
    },
    {
      "q": "scr[1]",
      "d_net": "n0571",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[0] : scr[1]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0038"
    },
    {
      "q": "scr[20]",
      "d_net": "n0590",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[19] : scr[20]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0057"
    },
    {
      "q": "scr[21]",
      "d_net": "n0591",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[20] : scr[21]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0058"
    },
    {
      "q": "scr[22]",
      "d_net": "n0592",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[21] : scr[22]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0059"
    },
    {
      "q": "scr[23]",
      "d_net": "n0593",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[22] : scr[23]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0060"
    },
    {
      "q": "scr[24]",
      "d_net": "n0594",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[23] : scr[24]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0061"
    },
    {
      "q": "scr[25]",
      "d_net": "n0595",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[24] : scr[25]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0062"
    },
    {
      "q": "scr[26]",
      "d_net": "n0596",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[25] : scr[26]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0063"
    },
    {
      "q": "scr[27]",
      "d_net": "n0597",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[26] : scr[27]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0064"
    },
    {
      "q": "scr[28]",
      "d_net": "n0598",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[27] : scr[28]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0065"
    },
    {
      "q": "scr[29]",
      "d_net": "n0599",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[28] : scr[29]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0066"
    },
    {
      "q": "scr[2]",
      "d_net": "n0572",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[1] : scr[2]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0039"
    },
    {
      "q": "scr[30]",
      "d_net": "n0600",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[29] : scr[30]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0067"
    },
    {
      "q": "scr[31]",
      "d_net": "n0601",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[30] : scr[31]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0068"
    },
    {
      "q": "scr[3]",
      "d_net": "n0573",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[2] : scr[3]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0040"
    },
    {
      "q": "scr[4]",
      "d_net": "n0574",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[3] : scr[4]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0041"
    },
    {
      "q": "scr[5]",
      "d_net": "n0575",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[4] : scr[5]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0042"
    },
    {
      "q": "scr[6]",
      "d_net": "n0576",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[5] : scr[6]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0043"
    },
    {
      "q": "scr[7]",
      "d_net": "n0577",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[6] : scr[7]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0044"
    },
    {
      "q": "scr[8]",
      "d_net": "n0578",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[7] : scr[8]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0045"
    },
    {
      "q": "scr[9]",
      "d_net": "n0579",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "~state[0] & state[1] & ~state[2] ? scr[8] : scr[9]",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0046"
    },
    {
      "q": "state[0]",
      "d_net": "n0030",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4] ? 1'b1 : 1'b0 : state[0] & ~state[1] & ~state[2] ? 1'b0 : ~state[0] & ~state[1] & ~state[2] ? start ? 1'b1 : 1'b0 : 1'b0",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0086"
    },
    {
      "q": "state[1]",
      "d_net": "n0037",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? 1'b1 : state[0] & ~state[1] & ~state[2] ? 1'b1 : 1'b0",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0087"
    },
    {
      "q": "state[2]",
      "d_net": "n0044",
      "clock": "clk",
      "async_reset": {
        "signal": "rst_n",
        "active": "low",
        "value": "0"
      },
      "next_expr": "1'b0",
      "cell": "DFFR_X1",
      "instance": "U_DFFR_0088"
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
module recovered_large_mixed_datapath_netlist (
    input wire clk,
    input wire rst_n,
    input wire start,
    input wire [1:0] mode,
    input wire [15:0] data_in,
    input wire [15:0] key,
    output reg [15:0] digest,
    output reg done,
    output wire [2:0] state_dbg
);

    reg [15:0] acc;
    reg [4:0] cnt;
    reg [15:0] lfsr;
    reg [31:0] scr;
    reg [2:0] state;

    assign state_dbg[0] = state[0];
    assign state_dbg[1] = state[1];
    assign state_dbg[2] = state[2];

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            acc[0] <= 1'b0;
            acc[10] <= 1'b0;
            acc[11] <= 1'b0;
            acc[12] <= 1'b0;
            acc[13] <= 1'b0;
            acc[14] <= 1'b0;
            acc[15] <= 1'b0;
            acc[1] <= 1'b0;
            acc[2] <= 1'b0;
            acc[3] <= 1'b0;
            acc[4] <= 1'b0;
            acc[5] <= 1'b0;
            acc[6] <= 1'b0;
            acc[7] <= 1'b0;
            acc[8] <= 1'b0;
            acc[9] <= 1'b0;
            cnt[0] <= 1'b0;
            cnt[1] <= 1'b0;
            cnt[2] <= 1'b0;
            cnt[3] <= 1'b0;
            cnt[4] <= 1'b0;
            digest[0] <= 1'b0;
            digest[10] <= 1'b0;
            digest[11] <= 1'b0;
            digest[12] <= 1'b0;
            digest[13] <= 1'b0;
            digest[14] <= 1'b0;
            digest[15] <= 1'b0;
            digest[1] <= 1'b0;
            digest[2] <= 1'b0;
            digest[3] <= 1'b0;
            digest[4] <= 1'b0;
            digest[5] <= 1'b0;
            digest[6] <= 1'b0;
            digest[7] <= 1'b0;
            digest[8] <= 1'b0;
            digest[9] <= 1'b0;
            done <= 1'b0;
            lfsr[0] <= 1'b0;
            lfsr[10] <= 1'b0;
            lfsr[11] <= 1'b0;
            lfsr[12] <= 1'b0;
            lfsr[13] <= 1'b0;
            lfsr[14] <= 1'b0;
            lfsr[15] <= 1'b0;
            lfsr[1] <= 1'b0;
            lfsr[2] <= 1'b0;
            lfsr[3] <= 1'b0;
            lfsr[4] <= 1'b0;
            lfsr[5] <= 1'b0;
            lfsr[6] <= 1'b0;
            lfsr[7] <= 1'b0;
            lfsr[8] <= 1'b0;
            lfsr[9] <= 1'b0;
            scr[0] <= 1'b0;
            scr[10] <= 1'b0;
            scr[11] <= 1'b0;
            scr[12] <= 1'b0;
            scr[13] <= 1'b0;
            scr[14] <= 1'b0;
            scr[15] <= 1'b0;
            scr[16] <= 1'b0;
            scr[17] <= 1'b0;
            scr[18] <= 1'b0;
            scr[19] <= 1'b0;
            scr[1] <= 1'b0;
            scr[20] <= 1'b0;
            scr[21] <= 1'b0;
            scr[22] <= 1'b0;
            scr[23] <= 1'b0;
            scr[24] <= 1'b0;
            scr[25] <= 1'b0;
            scr[26] <= 1'b0;
            scr[27] <= 1'b0;
            scr[28] <= 1'b0;
            scr[29] <= 1'b0;
            scr[2] <= 1'b0;
            scr[30] <= 1'b0;
            scr[31] <= 1'b0;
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
            acc[0] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[0] ^ key[0] ^ lfsr[0] : acc[15] ^ data_in[0] : mode[0] ? acc[0] ^ key[0] ^ cnt[0] : acc[0] ^ (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[0] ^ key[0] : acc[0];
            acc[10] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10] ^ ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) : acc[9] ^ data_in[10] : mode[0] ? acc[10] ^ key[10] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) : acc[10] ^ (lfsr[10] ^ data_in[10]) ^ (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) : state[0] & ~state[1] & ~state[2] ? data_in[10] ^ key[10] : acc[10];
            acc[11] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11] ^ ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) : acc[10] ^ data_in[11] : mode[0] ? acc[11] ^ key[11] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) : acc[11] ^ (lfsr[11] ^ data_in[11]) ^ (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) : state[0] & ~state[1] & ~state[2] ? data_in[11] ^ key[11] : acc[11];
            acc[12] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12] ^ ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) : acc[11] ^ data_in[12] : mode[0] ? acc[12] ^ key[12] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) : acc[12] ^ (lfsr[12] ^ data_in[12]) ^ (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) : state[0] & ~state[1] & ~state[2] ? data_in[12] ^ key[12] : acc[12];
            acc[13] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) ^ lfsr[13] ^ ((acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11]))) & lfsr[12] | ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) & (acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12])) : acc[12] ^ data_in[13] : mode[0] ? acc[13] ^ key[13] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) & (acc[12] ^ key[12]) : acc[13] ^ (lfsr[13] ^ data_in[13]) ^ (acc[12] & (lfsr[12] ^ data_in[12]) | (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) & (acc[12] ^ (lfsr[12] ^ data_in[12]))) : state[0] & ~state[1] & ~state[2] ? data_in[13] ^ key[13] : acc[13];
            acc[14] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[14] ^ key[14] ^ (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13])) ^ lfsr[14] ^ ((acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12]))) & lfsr[13] | ((acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11]))) & lfsr[12] | ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) & (acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12])) & (acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) ^ lfsr[13])) : acc[13] ^ data_in[14] : mode[0] ? acc[14] ^ key[14] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) & (acc[12] ^ key[12]) & (acc[13] ^ key[13]) : acc[14] ^ (lfsr[14] ^ data_in[14]) ^ (acc[13] & (lfsr[13] ^ data_in[13]) | (acc[12] & (lfsr[12] ^ data_in[12]) | (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) & (acc[12] ^ (lfsr[12] ^ data_in[12]))) & (acc[13] ^ (lfsr[13] ^ data_in[13]))) : state[0] & ~state[1] & ~state[2] ? data_in[14] ^ key[14] : acc[14];
            acc[15] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[15] ^ key[15] ^ (acc[14] & key[14] | (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13])) & (acc[14] ^ key[14])) ^ lfsr[15] ^ ((acc[14] ^ key[14] ^ (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13]))) & lfsr[14] | ((acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12]))) & lfsr[13] | ((acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11]))) & lfsr[12] | ((acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10]))) & lfsr[11] | ((acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9]))) & lfsr[10] | ((acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8]))) & lfsr[9] | ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) & (acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9])) & (acc[10] ^ key[10] ^ (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) ^ lfsr[10])) & (acc[11] ^ key[11] ^ (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) ^ lfsr[11])) & (acc[12] ^ key[12] ^ (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) ^ lfsr[12])) & (acc[13] ^ key[13] ^ (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) ^ lfsr[13])) & (acc[14] ^ key[14] ^ (acc[13] & key[13] | (acc[12] & key[12] | (acc[11] & key[11] | (acc[10] & key[10] | (acc[9] & key[9] | (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) & (acc[9] ^ key[9])) & (acc[10] ^ key[10])) & (acc[11] ^ key[11])) & (acc[12] ^ key[12])) & (acc[13] ^ key[13])) ^ lfsr[14])) : acc[14] ^ data_in[15] : mode[0] ? acc[15] ^ key[15] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) & (acc[9] ^ key[9]) & (acc[10] ^ key[10]) & (acc[11] ^ key[11]) & (acc[12] ^ key[12]) & (acc[13] ^ key[13]) & (acc[14] ^ key[14]) : acc[15] ^ (lfsr[15] ^ data_in[15]) ^ (acc[14] & (lfsr[14] ^ data_in[14]) | (acc[13] & (lfsr[13] ^ data_in[13]) | (acc[12] & (lfsr[12] ^ data_in[12]) | (acc[11] & (lfsr[11] ^ data_in[11]) | (acc[10] & (lfsr[10] ^ data_in[10]) | (acc[9] & (lfsr[9] ^ data_in[9]) | (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) & (acc[9] ^ (lfsr[9] ^ data_in[9]))) & (acc[10] ^ (lfsr[10] ^ data_in[10]))) & (acc[11] ^ (lfsr[11] ^ data_in[11]))) & (acc[12] ^ (lfsr[12] ^ data_in[12]))) & (acc[13] ^ (lfsr[13] ^ data_in[13]))) & (acc[14] ^ (lfsr[14] ^ data_in[14]))) : state[0] & ~state[1] & ~state[2] ? data_in[15] ^ key[15] : acc[15];
            acc[1] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1] ^ (acc[0] ^ key[0]) & lfsr[0] : acc[0] ^ data_in[1] : mode[0] ? acc[1] ^ key[1] ^ cnt[1] ^ (acc[0] ^ key[0]) & cnt[0] : acc[1] ^ (lfsr[1] ^ data_in[1]) ^ acc[0] & (lfsr[0] ^ data_in[0]) : state[0] & ~state[1] & ~state[2] ? data_in[1] ^ key[1] : acc[1];
            acc[2] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2] ^ ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) : acc[1] ^ data_in[2] : mode[0] ? acc[2] ^ key[2] ^ cnt[2] ^ ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) : acc[2] ^ (lfsr[2] ^ data_in[2]) ^ (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) : state[0] & ~state[1] & ~state[2] ? data_in[2] ^ key[2] : acc[2];
            acc[3] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3] ^ ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) : acc[2] ^ data_in[3] : mode[0] ? acc[3] ^ key[3] ^ cnt[3] ^ ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) : acc[3] ^ (lfsr[3] ^ data_in[3]) ^ (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) : state[0] & ~state[1] & ~state[2] ? data_in[3] ^ key[3] : acc[3];
            acc[4] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4] ^ ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) : acc[3] ^ data_in[4] : mode[0] ? acc[4] ^ key[4] ^ cnt[4] ^ ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) : acc[4] ^ (lfsr[4] ^ data_in[4]) ^ (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) : state[0] & ~state[1] & ~state[2] ? data_in[4] ^ key[4] : acc[4];
            acc[5] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5] ^ ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) : acc[4] ^ data_in[5] : mode[0] ? acc[5] ^ key[5] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) : acc[5] ^ (lfsr[5] ^ data_in[5]) ^ (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) : state[0] & ~state[1] & ~state[2] ? data_in[5] ^ key[5] : acc[5];
            acc[6] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6] ^ ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) : acc[5] ^ data_in[6] : mode[0] ? acc[6] ^ key[6] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) : acc[6] ^ (lfsr[6] ^ data_in[6]) ^ (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) : state[0] & ~state[1] & ~state[2] ? data_in[6] ^ key[6] : acc[6];
            acc[7] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7] ^ ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) : acc[6] ^ data_in[7] : mode[0] ? acc[7] ^ key[7] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) : acc[7] ^ (lfsr[7] ^ data_in[7]) ^ (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) : state[0] & ~state[1] & ~state[2] ? data_in[7] ^ key[7] : acc[7];
            acc[8] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8] ^ ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) : acc[7] ^ data_in[8] : mode[0] ? acc[8] ^ key[8] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) : acc[8] ^ (lfsr[8] ^ data_in[8]) ^ (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) : state[0] & ~state[1] & ~state[2] ? data_in[8] ^ key[8] : acc[8];
            acc[9] <= ~state[0] & state[1] & ~state[2] ? mode[1] ? mode[0] ? acc[9] ^ key[9] ^ (acc[8] & key[8] | (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) & (acc[8] ^ key[8])) ^ lfsr[9] ^ ((acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7]))) & lfsr[8] | ((acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6]))) & lfsr[7] | ((acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5]))) & lfsr[6] | ((acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4]))) & lfsr[5] | ((acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3]))) & lfsr[4] | ((acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2]))) & lfsr[3] | ((acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1]))) & lfsr[2] | ((acc[1] ^ key[1] ^ acc[0] & key[0]) & lfsr[1] | (acc[0] ^ key[0]) & lfsr[0] & (acc[1] ^ key[1] ^ acc[0] & key[0] ^ lfsr[1])) & (acc[2] ^ key[2] ^ (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) ^ lfsr[2])) & (acc[3] ^ key[3] ^ (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) ^ lfsr[3])) & (acc[4] ^ key[4] ^ (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) ^ lfsr[4])) & (acc[5] ^ key[5] ^ (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) ^ lfsr[5])) & (acc[6] ^ key[6] ^ (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) ^ lfsr[6])) & (acc[7] ^ key[7] ^ (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) ^ lfsr[7])) & (acc[8] ^ key[8] ^ (acc[7] & key[7] | (acc[6] & key[6] | (acc[5] & key[5] | (acc[4] & key[4] | (acc[3] & key[3] | (acc[2] & key[2] | (acc[1] & key[1] | acc[0] & key[0] & (acc[1] ^ key[1])) & (acc[2] ^ key[2])) & (acc[3] ^ key[3])) & (acc[4] ^ key[4])) & (acc[5] ^ key[5])) & (acc[6] ^ key[6])) & (acc[7] ^ key[7])) ^ lfsr[8])) : acc[8] ^ data_in[9] : mode[0] ? acc[9] ^ key[9] ^ ((acc[4] ^ key[4]) & cnt[4] | ((acc[3] ^ key[3]) & cnt[3] | ((acc[2] ^ key[2]) & cnt[2] | ((acc[1] ^ key[1]) & cnt[1] | (acc[0] ^ key[0]) & cnt[0] & (acc[1] ^ key[1] ^ cnt[1])) & (acc[2] ^ key[2] ^ cnt[2])) & (acc[3] ^ key[3] ^ cnt[3])) & (acc[4] ^ key[4] ^ cnt[4])) & (acc[5] ^ key[5]) & (acc[6] ^ key[6]) & (acc[7] ^ key[7]) & (acc[8] ^ key[8]) : acc[9] ^ (lfsr[9] ^ data_in[9]) ^ (acc[8] & (lfsr[8] ^ data_in[8]) | (acc[7] & (lfsr[7] ^ data_in[7]) | (acc[6] & (lfsr[6] ^ data_in[6]) | (acc[5] & (lfsr[5] ^ data_in[5]) | (acc[4] & (lfsr[4] ^ data_in[4]) | (acc[3] & (lfsr[3] ^ data_in[3]) | (acc[2] & (lfsr[2] ^ data_in[2]) | (acc[1] & (lfsr[1] ^ data_in[1]) | acc[0] & (lfsr[0] ^ data_in[0]) & (acc[1] ^ (lfsr[1] ^ data_in[1]))) & (acc[2] ^ (lfsr[2] ^ data_in[2]))) & (acc[3] ^ (lfsr[3] ^ data_in[3]))) & (acc[4] ^ (lfsr[4] ^ data_in[4]))) & (acc[5] ^ (lfsr[5] ^ data_in[5]))) & (acc[6] ^ (lfsr[6] ^ data_in[6]))) & (acc[7] ^ (lfsr[7] ^ data_in[7]))) & (acc[8] ^ (lfsr[8] ^ data_in[8]))) : state[0] & ~state[1] & ~state[2] ? data_in[9] ^ key[9] : acc[9];
            cnt[0] <= ~state[0] & state[1] & ~state[2] ? ~cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[0];
            cnt[1] <= ~state[0] & state[1] & ~state[2] ? cnt[1] ^ cnt[0] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[1];
            cnt[2] <= ~state[0] & state[1] & ~state[2] ? cnt[2] ^ cnt[0] & cnt[1] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[2];
            cnt[3] <= ~state[0] & state[1] & ~state[2] ? cnt[3] ^ cnt[0] & cnt[1] & cnt[2] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[3];
            cnt[4] <= ~state[0] & state[1] & ~state[2] ? cnt[4] ^ cnt[0] & cnt[1] & cnt[2] & cnt[3] : state[0] & ~state[1] & ~state[2] ? 1'b0 : cnt[4];
            digest[0] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[0] ^ scr[0] ^ scr[16] : digest[0];
            digest[10] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[10] ^ scr[10] ^ scr[26] : digest[10];
            digest[11] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[11] ^ scr[11] ^ scr[27] : digest[11];
            digest[12] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[12] ^ scr[12] ^ scr[28] : digest[12];
            digest[13] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[13] ^ scr[13] ^ scr[29] : digest[13];
            digest[14] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[14] ^ scr[14] ^ scr[30] : digest[14];
            digest[15] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[15] ^ scr[15] ^ scr[31] : digest[15];
            digest[1] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[1] ^ scr[1] ^ scr[17] : digest[1];
            digest[2] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[2] ^ scr[2] ^ scr[18] : digest[2];
            digest[3] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[3] ^ scr[3] ^ scr[19] : digest[3];
            digest[4] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[4] ^ scr[4] ^ scr[20] : digest[4];
            digest[5] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[5] ^ scr[5] ^ scr[21] : digest[5];
            digest[6] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[6] ^ scr[6] ^ scr[22] : digest[6];
            digest[7] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[7] ^ scr[7] ^ scr[23] : digest[7];
            digest[8] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[8] ^ scr[8] ^ scr[24] : digest[8];
            digest[9] <= ~state[0] & state[1] & ~state[2] & (cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4]) ? acc[9] ^ scr[9] ^ scr[25] : digest[9];
            done <= state[0] & state[1] & ~state[2];
            lfsr[0] <= ~state[0] & state[1] & ~state[2] ? lfsr[15] ^ lfsr[13] ^ lfsr[11] ^ data_in[0] ^ key[0] : lfsr[0];
            lfsr[10] <= ~state[0] & state[1] & ~state[2] ? lfsr[9] : lfsr[10];
            lfsr[11] <= ~state[0] & state[1] & ~state[2] ? lfsr[10] : lfsr[11];
            lfsr[12] <= ~state[0] & state[1] & ~state[2] ? lfsr[11] : lfsr[12];
            lfsr[13] <= ~state[0] & state[1] & ~state[2] ? lfsr[12] : lfsr[13];
            lfsr[14] <= ~state[0] & state[1] & ~state[2] ? lfsr[13] : lfsr[14];
            lfsr[15] <= ~state[0] & state[1] & ~state[2] ? lfsr[14] : lfsr[15];
            lfsr[1] <= ~state[0] & state[1] & ~state[2] ? lfsr[0] : lfsr[1];
            lfsr[2] <= ~state[0] & state[1] & ~state[2] ? lfsr[1] : lfsr[2];
            lfsr[3] <= ~state[0] & state[1] & ~state[2] ? lfsr[2] : lfsr[3];
            lfsr[4] <= ~state[0] & state[1] & ~state[2] ? lfsr[3] : lfsr[4];
            lfsr[5] <= ~state[0] & state[1] & ~state[2] ? lfsr[4] : lfsr[5];
            lfsr[6] <= ~state[0] & state[1] & ~state[2] ? lfsr[5] : lfsr[6];
            lfsr[7] <= ~state[0] & state[1] & ~state[2] ? lfsr[6] : lfsr[7];
            lfsr[8] <= ~state[0] & state[1] & ~state[2] ? lfsr[7] : lfsr[8];
            lfsr[9] <= ~state[0] & state[1] & ~state[2] ? lfsr[8] : lfsr[9];
            scr[0] <= ~state[0] & state[1] & ~state[2] ? scr[31] ^ scr[28] ^ scr[21] ^ scr[1] ^ acc[0] ^ data_in[15] ^ key[5] : scr[0];
            scr[10] <= ~state[0] & state[1] & ~state[2] ? scr[9] : scr[10];
            scr[11] <= ~state[0] & state[1] & ~state[2] ? scr[10] : scr[11];
            scr[12] <= ~state[0] & state[1] & ~state[2] ? scr[11] : scr[12];
            scr[13] <= ~state[0] & state[1] & ~state[2] ? scr[12] : scr[13];
            scr[14] <= ~state[0] & state[1] & ~state[2] ? scr[13] : scr[14];
            scr[15] <= ~state[0] & state[1] & ~state[2] ? scr[14] : scr[15];
            scr[16] <= ~state[0] & state[1] & ~state[2] ? scr[15] : scr[16];
            scr[17] <= ~state[0] & state[1] & ~state[2] ? scr[16] : scr[17];
            scr[18] <= ~state[0] & state[1] & ~state[2] ? scr[17] : scr[18];
            scr[19] <= ~state[0] & state[1] & ~state[2] ? scr[18] : scr[19];
            scr[1] <= ~state[0] & state[1] & ~state[2] ? scr[0] : scr[1];
            scr[20] <= ~state[0] & state[1] & ~state[2] ? scr[19] : scr[20];
            scr[21] <= ~state[0] & state[1] & ~state[2] ? scr[20] : scr[21];
            scr[22] <= ~state[0] & state[1] & ~state[2] ? scr[21] : scr[22];
            scr[23] <= ~state[0] & state[1] & ~state[2] ? scr[22] : scr[23];
            scr[24] <= ~state[0] & state[1] & ~state[2] ? scr[23] : scr[24];
            scr[25] <= ~state[0] & state[1] & ~state[2] ? scr[24] : scr[25];
            scr[26] <= ~state[0] & state[1] & ~state[2] ? scr[25] : scr[26];
            scr[27] <= ~state[0] & state[1] & ~state[2] ? scr[26] : scr[27];
            scr[28] <= ~state[0] & state[1] & ~state[2] ? scr[27] : scr[28];
            scr[29] <= ~state[0] & state[1] & ~state[2] ? scr[28] : scr[29];
            scr[2] <= ~state[0] & state[1] & ~state[2] ? scr[1] : scr[2];
            scr[30] <= ~state[0] & state[1] & ~state[2] ? scr[29] : scr[30];
            scr[31] <= ~state[0] & state[1] & ~state[2] ? scr[30] : scr[31];
            scr[3] <= ~state[0] & state[1] & ~state[2] ? scr[2] : scr[3];
            scr[4] <= ~state[0] & state[1] & ~state[2] ? scr[3] : scr[4];
            scr[5] <= ~state[0] & state[1] & ~state[2] ? scr[4] : scr[5];
            scr[6] <= ~state[0] & state[1] & ~state[2] ? scr[5] : scr[6];
            scr[7] <= ~state[0] & state[1] & ~state[2] ? scr[6] : scr[7];
            scr[8] <= ~state[0] & state[1] & ~state[2] ? scr[7] : scr[8];
            scr[9] <= ~state[0] & state[1] & ~state[2] ? scr[8] : scr[9];
            state[0] <= state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? cnt[0] & ~cnt[1] & ~cnt[2] & ~cnt[3] & cnt[4] ? 1'b1 : 1'b0 : state[0] & ~state[1] & ~state[2] ? 1'b0 : ~state[0] & ~state[1] & ~state[2] ? start ? 1'b1 : 1'b0 : 1'b0;
            state[1] <= state[0] & state[1] & ~state[2] ? ~start ? 1'b0 : 1'b1 : ~state[0] & state[1] & ~state[2] ? 1'b1 : state[0] & ~state[1] & ~state[2] ? 1'b1 : 1'b0;
            state[2] <= 1'b0;
        end
    end

endmodule

```
