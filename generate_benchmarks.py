#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class Builder:
    def __init__(self):
        self.wires = []
        self.insts = []
        self.g = 0
        self.d = 0
    def new(self, prefix='n'):
        n = f"{prefix}{self.g:04d}"
        self.g += 1
        self.wires.append(n)
        return n
    def inst(self, cell, ports, name=None):
        if name is None:
            name = f"U_{cell}_{len(self.insts):04d}"
        pstr = ", ".join(f".{k}({v})" for k,v in ports.items())
        self.insts.append(f"    {cell} {name} ({pstr});")
    def inv(self,a):
        y=self.new(); self.inst('INV_X1', {'A':a,'Y':y}); return y
    def buf(self,a,y=None):
        y=y or self.new(); self.inst('BUF_X1', {'A':a,'Y':y}); return y
    def and2(self,a,b):
        y=self.new(); self.inst('AND2_X1', {'A':a,'B':b,'Y':y}); return y
    def or2(self,a,b):
        y=self.new(); self.inst('OR2_X1', {'A':a,'B':b,'Y':y}); return y
    def xor2(self,a,b):
        y=self.new(); self.inst('XOR2_X1', {'A':a,'B':b,'Y':y}); return y
    def xnor2(self,a,b):
        y=self.new(); self.inst('XNOR2_X1', {'A':a,'B':b,'Y':y}); return y
    def mux(self,s,a,b): # s?b:a
        y=self.new(); self.inst('MUX2_X1', {'A':a,'B':b,'S':s,'Y':y}); return y
    def mux_to(self,s,a,b,y):
        self.inst('MUX2_X1', {'A':a,'B':b,'S':s,'Y':y}); return y
    def and_list(self,xs):
        if not xs: return "1'b1"
        y=xs[0]
        for x in xs[1:]: y=self.and2(y,x)
        return y
    def or_list(self,xs):
        if not xs: return "1'b0"
        y=xs[0]
        for x in xs[1:]: y=self.or2(y,x)
        return y
    def xor_list(self,xs):
        if not xs: return "1'b0"
        y=xs[0]
        for x in xs[1:]: y=self.xor2(y,x)
        return y
    def eq_const(self,bits,value): # bits LSB-first
        terms=[]
        for i,b in enumerate(bits):
            terms.append(b if ((value>>i)&1) else self.inv(b))
        return self.and_list(terms)
    def add(self,a,b,cin="1'b0"):
        # ripple adder, bits LSB-first. b can be shorter.
        n=max(len(a),len(b))
        s=[]; c=cin
        for i in range(n):
            ai=a[i] if i<len(a) else "1'b0"
            bi=b[i] if i<len(b) else "1'b0"
            axb=self.xor2(ai,bi)
            s.append(self.xor2(axb,c))
            ab=self.and2(ai,bi)
            caxb=self.and2(c,axb)
            c=self.or2(ab,caxb)
        return s
    def dffr(self,q,d,clk='clk',rn='rst_n'):
        self.inst('DFFR_X1', {'D':d,'CK':clk,'RN':rn,'Q':q}, name=f"U_DFFR_{self.d:04d}")
        self.d += 1
    def dff(self,q,d,clk='clk'):
        self.inst('DFF_X1', {'D':d,'CK':clk,'Q':q}, name=f"U_DFF_{self.d:04d}")
        self.d += 1
    def write_module(self,path,module,ports,decls):
        with open(path,'w') as f:
            f.write(f"module {module} (\n    "+",\n    ".join(ports)+"\n);\n")
            for kind,width,names in decls:
                rng=f" [{width-1}:0]" if width>1 else ""
                f.write(f"    {kind}{rng} "+", ".join(names)+";\n")
            if self.wires:
                # chunk wire declarations
                for i in range(0,len(self.wires),8):
                    f.write("    wire "+", ".join(self.wires[i:i+8])+";\n")
            f.write("\n")
            f.write("\n".join(self.insts))
            f.write("\nendmodule\n")

def bitv(name,n): return [f"{name}[{i}]" for i in range(n)]

def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s)

def comb_mux():
    d=ROOT/'benchmarks/comb_mux'; d.mkdir(parents=True, exist_ok=True)
    b=Builder();
    a=bitv('a',4); bv=bitv('b',4); y=bitv('y',4)
    for i in range(4):
        m=b.mux('sel',a[i],bv[i])
        inv=b.inv(m)
        b.mux_to('invert',m,inv,y[i])
    p=b.xor_list(y)
    b.buf(p,'parity')
    b.write_module(d/'netlist.v','comb_mux_netlist',['a','b','sel','invert','y','parity'],[
        ('input',4,['a']),('input',4,['b']),('input',1,['sel','invert']),('output',4,['y']),('output',1,['parity'])])
    write(d/'original_rtl.v',"""module comb_mux_original (
    input  wire [3:0] a,
    input  wire [3:0] b,
    input  wire       sel,
    input  wire       invert,
    output wire [3:0] y,
    output wire       parity
);
    wire [3:0] muxed = sel ? b : a;
    assign y = invert ? ~muxed : muxed;
    assign parity = ^y;
endmodule
""")

def fsm_counter():
    d=ROOT/'benchmarks/fsm_counter'; d.mkdir(parents=True, exist_ok=True)
    b=Builder(); s=bitv('state_dbg',2); c=bitv('count',4)
    ns=[]
    is_idle=b.and2(b.inv(s[1]), b.inv(s[0]))
    is_run=b.and2(b.inv(s[1]), s[0])
    is_done=b.and2(s[1], b.inv(s[0]))
    cnt9=b.eq_const(c,9)
    # constants IDLE=00 RUN=01 DONE=10
    for bit in range(2):
        idle_bit="1'b0"
        run_bit="1'b1" if bit==0 else "1'b0"
        done_bit="1'b0" if bit==0 else "1'b1"
        ns_idle=b.mux('start', idle_bit, run_bit)
        ns_run=b.mux(cnt9, run_bit, done_bit)
        ns_done=b.mux('start', idle_bit, done_bit) # start=0 idle, start=1 done
        t0=b.mux(is_idle, "1'b0", ns_idle)
        t1=b.mux(is_run, t0, ns_run)
        t2=b.mux(is_done, t1, ns_done)
        ns.append(t2)
    inc=b.add(c,["1'b1","1'b0","1'b0","1'b0"])
    load_zero=b.and2(is_idle,'start')
    for i in range(4):
        run_or_hold=b.mux(is_run,c[i],inc[i])
        dnext=b.mux(load_zero,run_or_hold,"1'b0")
        b.dffr(c[i],dnext)
    for i in range(2): b.dffr(s[i],ns[i])
    b.dffr('done',is_done)
    b.write_module(d/'netlist.v','fsm_counter_netlist',['clk','rst_n','start','count','done','state_dbg'],[
        ('input',1,['clk','rst_n','start']),('output',4,['count']),('output',1,['done']),('output',2,['state_dbg'])])
    write(d/'original_rtl.v',"""module fsm_counter_original (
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
""")

def lfsr_scrambler():
    d=ROOT/'benchmarks/lfsr_scrambler'; d.mkdir(parents=True, exist_ok=True)
    b=Builder(); l=bitv('lfsr_out',8); sc=bitv('scr_out',16); data=bitv('data_in',8); key=bitv('key',8); mix=bitv('mix_out',8)
    lfb=b.xor_list([l[7],l[5],data[0],key[0]])
    sfb=b.xor_list([sc[15],sc[13],sc[12],sc[10],data[7],key[3],l[0]])
    lshift=[lfb]+l[0:7]  # next[0]=fb, next[1]=old0...
    sshift=[sfb]+sc[0:15]
    for i in range(8):
        dnext=b.mux('en',l[i],lshift[i])
        b.dffr(l[i],dnext)
    for i in range(16):
        dnext=b.mux('en',sc[i],sshift[i])
        b.dffr(sc[i],dnext)
    for i in range(8):
        tmp=b.xor2(l[i],sc[i]); tmp2=b.xor2(tmp,key[i]); b.buf(tmp2,mix[i])
    b.write_module(d/'netlist.v','lfsr_scrambler_netlist',['clk','rst_n','en','data_in','key','lfsr_out','scr_out','mix_out'],[
        ('input',1,['clk','rst_n','en']),('input',8,['data_in','key']),('output',8,['lfsr_out','mix_out']),('output',16,['scr_out'])])
    write(d/'original_rtl.v',"""module lfsr_scrambler_original (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        en,
    input  wire [7:0]  data_in,
    input  wire [7:0]  key,
    output reg  [7:0]  lfsr_out,
    output reg  [15:0] scr_out,
    output wire [7:0]  mix_out
);
    wire lfsr_feedback = lfsr_out[7] ^ lfsr_out[5] ^ data_in[0] ^ key[0];
    wire scr_feedback  = scr_out[15] ^ scr_out[13] ^ scr_out[12] ^ scr_out[10] ^ data_in[7] ^ key[3] ^ lfsr_out[0];
    assign mix_out = lfsr_out ^ scr_out[7:0] ^ key;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            lfsr_out <= 8'h00;
            scr_out  <= 16'h0000;
        end else if (en) begin
            lfsr_out <= {lfsr_out[6:0], lfsr_feedback};
            scr_out  <= {scr_out[14:0], scr_feedback};
        end
    end
endmodule
""")

def mixed_datapath():
    d=ROOT/'benchmarks/mixed_datapath'; d.mkdir(parents=True, exist_ok=True)
    b=Builder(); state=bitv('state',3); acc=bitv('acc',8); cnt=bitv('cnt',4); l=bitv('lfsr',8); sc=bitv('scr',16); digest=bitv('digest',8); data=bitv('data_in',8); key=bitv('key',8); mode=bitv('mode',2)
    # output state debug buffers
    for i in range(3): b.buf(state[i], f'state_dbg[{i}]')
    is_idle=b.eq_const(state,0); is_load=b.eq_const(state,1); is_mix=b.eq_const(state,2); is_done=b.eq_const(state,3)
    cnt9=b.eq_const(cnt,9); nstart=b.inv('start')
    # next state with constants: IDLE=0 LOAD=1 MIX=2 DONE=3
    ns=[]
    for bit in range(3):
        idle="1'b0"
        load="1'b1" if bit==0 else "1'b0"
        mix="1'b1" if bit==1 else "1'b0"
        done="1'b1" if bit in [0,1] else "1'b0"
        ns_idle=b.mux('start', idle, load)
        ns_load=mix
        ns_mix=b.mux(cnt9, mix, done)
        ns_done=b.mux(nstart, done, idle) # if !start then idle else done; sel=nstart, A=done, B=idle
        t=b.mux(is_idle,idle,ns_idle)
        t=b.mux(is_load,t,ns_load)
        t=b.mux(is_mix,t,ns_mix)
        t=b.mux(is_done,t,ns_done)
        ns.append(t)
    # acc datapath
    load_acc=[b.xor2(data[i],key[i]) for i in range(8)]
    lxor_data=[b.xor2(l[i],data[i]) for i in range(8)]
    mode00=b.add(acc,lxor_data)
    axk=[b.xor2(acc[i],key[i]) for i in range(8)]
    cnt_ext=cnt+["1'b0"]*4
    mode01=b.add(axk,cnt_ext)
    rot=[acc[7]]+acc[0:7]  # next bit i = old i-1, bit0=old7 (rotate-left in vector text depends convention)
    mode10=[b.xor2(rot[i],data[i]) for i in range(8)]
    tmp=b.add(acc,key); mode11=b.add(tmp,l)
    mode_sel=[]
    m01=mode[0]; m10=mode[1]
    for i in range(8):
        a=b.mux(m01,mode00[i],mode01[i])
        c=b.mux(m01,mode10[i],mode11[i])
        mode_sel.append(b.mux(m10,a,c))
    for i in range(8):
        t=b.mux(is_load,acc[i],load_acc[i])
        t=b.mux(is_mix,t,mode_sel[i])
        b.dffr(acc[i],t)
    # counter
    inc=b.add(cnt,["1'b1","1'b0","1'b0","1'b0"])
    for i in range(4):
        t=b.mux(is_load,cnt[i],"1'b0")
        t=b.mux(is_mix,t,inc[i])
        b.dffr(cnt[i],t)
    # lfsr/scr shift in MIX, hold otherwise
    lfb=b.xor_list([l[7],l[5],data[0],key[0]])
    sfb=b.xor_list([sc[15],sc[13],sc[12],sc[10],acc[0],data[7]])
    lshift=[lfb]+l[0:7]
    sshift=[sfb]+sc[0:15]
    for i in range(8):
        t=b.mux(is_mix,l[i],lshift[i]); b.dffr(l[i],t)
    for i in range(16):
        t=b.mux(is_mix,sc[i],sshift[i]); b.dffr(sc[i],t)
    # digest update when leaving MIX to DONE
    update_digest=b.and2(is_mix,cnt9)
    for i in range(8):
        x=b.xor2(acc[i],sc[i]); x=b.xor2(x,sc[i+8])
        t=b.mux(update_digest,digest[i],x)
        b.dffr(digest[i],t)
    b.dffr('done',is_done)
    for i in range(3): b.dffr(state[i],ns[i])
    b.write_module(d/'netlist.v','mixed_datapath_netlist',['clk','rst_n','start','mode','data_in','key','digest','done','state_dbg'],[
        ('input',1,['clk','rst_n','start']),('input',2,['mode']),('input',8,['data_in','key']),('output',8,['digest']),('output',1,['done']),('output',3,['state_dbg']),('wire',3,['state']),('wire',8,['acc','lfsr']),('wire',4,['cnt']),('wire',16,['scr'])])
    write(d/'original_rtl.v',"""module mixed_datapath_original (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        start,
    input  wire [1:0]  mode,
    input  wire [7:0]  data_in,
    input  wire [7:0]  key,
    output reg  [7:0]  digest,
    output reg         done,
    output wire [2:0]  state_dbg
);
    localparam IDLE = 3'd0, LOAD = 3'd1, MIX = 3'd2, DONE = 3'd3;
    reg [2:0]  state;
    reg [7:0]  acc;
    reg [3:0]  cnt;
    reg [7:0]  lfsr;
    reg [15:0] scr;
    assign state_dbg = state;

    wire lfsr_feedback = lfsr[7] ^ lfsr[5] ^ data_in[0] ^ key[0];
    wire scr_feedback  = scr[15] ^ scr[13] ^ scr[12] ^ scr[10] ^ acc[0] ^ data_in[7];

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= IDLE;
            acc <= 8'h00;
            cnt <= 4'h0;
            lfsr <= 8'h00;
            scr <= 16'h0000;
            digest <= 8'h00;
            done <= 1'b0;
        end else begin
            done <= (state == DONE);
            case (state)
                IDLE: if (start) state <= LOAD;
                LOAD: begin
                    state <= MIX;
                    acc <= data_in ^ key;
                    cnt <= 4'h0;
                end
                MIX: begin
                    case (mode)
                        2'b00: acc <= acc + (lfsr ^ data_in);
                        2'b01: acc <= (acc ^ key) + {4'b0000, cnt};
                        2'b10: acc <= {acc[6:0], acc[7]} ^ data_in;
                        2'b11: acc <= acc + key + lfsr;
                    endcase
                    cnt <= cnt + 4'd1;
                    lfsr <= {lfsr[6:0], lfsr_feedback};
                    scr <= {scr[14:0], scr_feedback};
                    if (cnt == 4'd9) begin
                        digest <= acc ^ scr[7:0] ^ scr[15:8];
                        state <= DONE;
                    end
                end
                DONE: if (!start) state <= IDLE;
                default: state <= IDLE;
            endcase
        end
    end
endmodule
""")

def stdcells():
    write(ROOT/'docs/stdcells_functional.v',"""// Minimal functional standard-cell models used by the included benchmarks.
module INV_X1(input A, output Y); assign Y = ~A; endmodule
module BUF_X1(input A, output Y); assign Y = A; endmodule
module AND2_X1(input A, input B, output Y); assign Y = A & B; endmodule
module OR2_X1(input A, input B, output Y); assign Y = A | B; endmodule
module XOR2_X1(input A, input B, output Y); assign Y = A ^ B; endmodule
module XNOR2_X1(input A, input B, output Y); assign Y = ~(A ^ B); endmodule
module MUX2_X1(input A, input B, input S, output Y); assign Y = S ? B : A; endmodule
module DFF_X1(input D, input CK, output reg Q); always @(posedge CK) Q <= D; endmodule
module DFFR_X1(input D, input CK, input RN, output reg Q); always @(posedge CK or negedge RN) if (!RN) Q <= 1'b0; else Q <= D; endmodule
""")
    write(ROOT/'docs/standard_cell_subset.md',"""# Supported standard-cell subset

The baseline parser recognizes named-port Verilog instances for these families:

- `INV`, `BUF`
- `AND`, `NAND`, `OR`, `NOR`, `XOR`, `XNOR`
- `MUX2` / `MX`
- `AOI21`, `OAI21`
- D flip-flops with common pins: `D`, `CK`/`CLK`, `Q`
- Async reset/set pins: `RN`, `RSTN`, `R`, `RST`, `SN`, `SETN`, `S`, `SET`

The benchmarks use a small generic library with cells like `AND2_X1`, `MUX2_X1`, and `DFFR_X1`.
To support a real PDK library, extend `comb_expr()` and `parse_ff()` in `src/netlist2rtl.py`.
""")

if __name__=='__main__':
    comb_mux(); fsm_counter(); lfsr_scrambler(); mixed_datapath(); stdcells()
