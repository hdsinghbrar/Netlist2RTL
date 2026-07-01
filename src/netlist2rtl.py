#!/usr/bin/env python3
"""
netlist2rtl.py - baseline standard-cell netlist to direct RTL recovery tool.

Scope:
  * Parses a practical subset of structural Verilog standard-cell netlists.
  * Recovers combinational Boolean equations and DFF-based sequential RTL.
  * Emits a readable direct RTL approximation plus a JSON IR.

This is a research baseline, not a replacement for commercial decompilers.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Set, Iterable

# -----------------------------------------------------------------------------
# Boolean expression classes
# -----------------------------------------------------------------------------

def verilog_signal_name(name: str) -> str:
    name = name.strip()
    if not name.startswith("\\"):
        return name
    body = name[1:].strip()
    bit = re.fullmatch(r"([A-Za-z_][\w$]*)\[(\d+)\]", body)
    if bit:
        return f"{bit.group(1)}[{bit.group(2)}]"
    if re.fullmatch(r"[A-Za-z_][\w$]*", body):
        return body
    return f"\\{body} "


class Expr:
    def simplify(self) -> "Expr":
        return self

    def verilog(self, parent_prec: int = 0) -> str:
        raise NotImplementedError

    def deps(self) -> Set[str]:
        return set()

    def to_dict(self):
        return {"type": self.__class__.__name__, "verilog": self.verilog()}

@dataclass(frozen=True)
class Const(Expr):
    val: str  # "0", "1", "x"

    def verilog(self, parent_prec: int = 0) -> str:
        if self.val in {"0", "1"}:
            return f"1'b{self.val}"
        return "1'bx"

    def to_dict(self):
        return {"type": "const", "value": self.val}

@dataclass(frozen=True)
class Sig(Expr):
    name: str

    def verilog(self, parent_prec: int = 0) -> str:
        return verilog_signal_name(self.name)

    def deps(self) -> Set[str]:
        return {self.name}

    def to_dict(self):
        return {"type": "signal", "name": self.name}

@dataclass(frozen=True)
class Not(Expr):
    x: Expr

    def simplify(self) -> Expr:
        x = self.x.simplify()
        if isinstance(x, Const):
            if x.val == "0": return Const("1")
            if x.val == "1": return Const("0")
        if isinstance(x, Not):
            return x.x.simplify()
        return Not(x)

    def verilog(self, parent_prec: int = 0) -> str:
        s = f"~{self.x.verilog(4)}"
        return f"({s})" if parent_prec > 4 else s

    def deps(self) -> Set[str]:
        return self.x.deps()

    def to_dict(self):
        return {"type": "not", "x": self.x.to_dict(), "verilog": self.verilog()}

@dataclass(frozen=True)
class Bin(Expr):
    op: str  # &, |, ^
    a: Expr
    b: Expr

    def simplify(self) -> Expr:
        a = self.a.simplify()
        b = self.b.simplify()
        if self.op == "&":
            if isinstance(a, Const) and a.val == "0": return Const("0")
            if isinstance(b, Const) and b.val == "0": return Const("0")
            if isinstance(a, Const) and a.val == "1": return b
            if isinstance(b, Const) and b.val == "1": return a
            if a == b: return a
        if self.op == "|":
            if isinstance(a, Const) and a.val == "1": return Const("1")
            if isinstance(b, Const) and b.val == "1": return Const("1")
            if isinstance(a, Const) and a.val == "0": return b
            if isinstance(b, Const) and b.val == "0": return a
            if a == b: return a
        if self.op == "^":
            if isinstance(a, Const) and a.val == "0": return b
            if isinstance(b, Const) and b.val == "0": return a
            if isinstance(a, Const) and a.val == "1": return Not(b).simplify()
            if isinstance(b, Const) and b.val == "1": return Not(a).simplify()
            if a == b: return Const("0")
        return Bin(self.op, a, b)

    def _prec(self) -> int:
        return {"|": 1, "^": 2, "&": 3}[self.op]

    def verilog(self, parent_prec: int = 0) -> str:
        p = self._prec()
        s = f"{self.a.verilog(p)} {self.op} {self.b.verilog(p + 1)}"
        return f"({s})" if p < parent_prec else s

    def deps(self) -> Set[str]:
        return self.a.deps() | self.b.deps()

    def to_dict(self):
        return {"type": "bin", "op": self.op, "a": self.a.to_dict(), "b": self.b.to_dict(), "verilog": self.verilog()}

@dataclass(frozen=True)
class Mux(Expr):
    sel: Expr
    a: Expr  # selected when sel == 0
    b: Expr  # selected when sel == 1

    def simplify(self) -> Expr:
        sel = self.sel.simplify()
        a = self.a.simplify()
        b = self.b.simplify()
        if isinstance(sel, Const):
            if sel.val == "0": return a
            if sel.val == "1": return b
        if a == b: return a
        return Mux(sel, a, b)

    def verilog(self, parent_prec: int = 0) -> str:
        s = f"{self.sel.verilog()} ? {self.b.verilog()} : {self.a.verilog()}"
        return f"({s})" if parent_prec > 0 else s

    def deps(self) -> Set[str]:
        return self.sel.deps() | self.a.deps() | self.b.deps()

    def to_dict(self):
        return {"type": "mux", "sel": self.sel.to_dict(), "zero": self.a.to_dict(), "one": self.b.to_dict(), "verilog": self.verilog()}

@dataclass(frozen=True)
class RawExpr(Expr):
    text: str
    dependencies: Set[str]

    def verilog(self, parent_prec: int = 0) -> str:
        return f"({self.text})" if parent_prec > 0 else self.text

    def deps(self) -> Set[str]:
        return set(self.dependencies)

    def to_dict(self):
        return {"type": "raw", "verilog": self.text, "deps": sorted(self.dependencies)}

def fold_bin(op: str, xs: Iterable[Expr]) -> Expr:
    xs = list(xs)
    if not xs:
        return Const("1" if op == "&" else "0")
    out = xs[0]
    for x in xs[1:]:
        out = Bin(op, out, x).simplify()
    return out.simplify()

# -----------------------------------------------------------------------------
# Netlist parser
# -----------------------------------------------------------------------------

@dataclass
class Instance:
    cell: str
    name: str
    ports: Dict[str, str]

@dataclass
class SignalDecl:
    direction: str  # input, output, wire, internal
    msb: int = 0
    lsb: int = 0

    @property
    def width(self) -> int:
        return abs(self.msb - self.lsb) + 1

    def bits(self, name: str) -> List[str]:
        if self.width == 1:
            return [name]
        step = 1 if self.lsb <= self.msb else -1
        return [f"{name}[{i}]" for i in range(self.lsb, self.msb + step, step)]

@dataclass
class Netlist:
    module: str
    ports: List[str]
    decls: Dict[str, SignalDecl]
    instances: List[Instance]

COMMENT_RE = re.compile(r"//.*?$|/\*.*?\*/", re.S | re.M)


def strip_comments(text: str) -> str:
    return COMMENT_RE.sub("", text)


def split_names(s: str) -> List[str]:
    names = []
    for part in s.split(','):
        part = part.strip()
        if not part:
            continue
        part = re.sub(r"=.*$", "", part).strip()
        part = part.replace("wire ", "").replace("reg ", "").strip()
        names.append(part)
    return names


def parse_netlist(path: Path, module: Optional[str] = None) -> Netlist:
    text = strip_comments(path.read_text())
    mod_pat = re.compile(r"module\s+(\w+)\s*\((.*?)\)\s*;(.*?)endmodule", re.S)
    mods = mod_pat.findall(text)
    if not mods:
        raise ValueError(f"No Verilog module found in {path}")
    chosen = None
    for m in mods:
        if module is None or m[0] == module:
            chosen = m
            break
    if chosen is None:
        raise ValueError(f"Module {module!r} not found")
    mod_name, port_blob, body = chosen
    ports = [p.strip() for p in port_blob.replace('\n', ' ').split(',') if p.strip()]

    decls: Dict[str, SignalDecl] = {}
    decl_re = re.compile(r"\b(input|output|inout|wire)\b\s*(?:wire|reg)?\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*([^;]+);", re.S)
    for kind, msb, lsb, names_blob in decl_re.findall(body):
        m = int(msb) if msb != "" else 0
        l = int(lsb) if lsb != "" else 0
        for name in split_names(names_blob):
            if name:
                decls[name] = SignalDecl(kind, m, l)

    # Also handle ANSI-style declarations in the module port list.
    ansi_re = re.compile(r"\b(input|output|inout)\b\s*(?:wire|reg)?\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*([A-Za-z_][\w$]*)")
    clean_ports = []
    for item in ports:
        ma = ansi_re.search(item)
        if ma:
            kind, msb, lsb, name = ma.groups()
            decls[name] = SignalDecl(kind, int(msb) if msb else 0, int(lsb) if lsb else 0)
            clean_ports.append(name)
        else:
            clean_ports.append(item)
    ports = clean_ports

    ident_re = r"(?:[A-Za-z_][\w$]*|\\[^\s\(\),;]+)"
    inst_re = re.compile(
        rf"\b(?!module\b|input\b|output\b|inout\b|wire\b|assign\b)([A-Za-z_][\w$]*)\s+({ident_re})\s*\((.*?)\)\s*;",
        re.S,
    )
    instances: List[Instance] = []
    for cell, name, pblob in inst_re.findall(body):
        # Skip false positives that are declarations accidentally captured.
        if cell in {"if", "else", "always", "assign"}:
            continue
        ports_map = {}
        port_name_re = r"(?:[A-Za-z_][\w$]*|\\[^\s\(\),;]+)"
        for pname, net in re.findall(rf"\.({port_name_re})\s*\(\s*([^\)]*?)\s*\)", pblob, re.S):
            ports_map[normalize_port_name(pname)] = normalize_net(net.strip())
        if ports_map:
            instances.append(Instance(cell, name, ports_map))
    return Netlist(mod_name, ports, decls, instances)


def normalize_port_name(p: str) -> str:
    p = p.strip()
    if p.startswith("\\"):
        return p[1:].strip()
    return p


def normalize_net(n: str) -> str:
    n = n.strip()
    n = n.replace(" ", "")
    if n in {"1'b0", "1'b1", "1'bx", "1'bz", "1'h0", "1'h1", "0", "1"}:
        if n in {"0", "1'b0", "1'h0"}: return "1'b0"
        if n in {"1", "1'b1", "1'h1"}: return "1'b1"
        return "1'bx"
    return n

# -----------------------------------------------------------------------------
# Standard-cell semantics
# -----------------------------------------------------------------------------

OUTPUT_PINS = {"Y", "Z", "ZN", "Q", "QN", "CO", "S", "SO", "OUT", "X", "DO"}
DFF_PREFIXES = ("DFF", "SDFF", "DF", "FD", "PDFF")
TEXTBOOK_VCELL_PREFIXES = ("VAND", "VNAND", "VOR", "VNOR", "VXOR", "VXNOR", "VNOT", "VBUF")


@dataclass(frozen=True)
class CellRule:
    """Semantic rule for one supported standard-cell family.

    This is the small library-mapping layer.  To add a new cell family, add
    aliases here first, then teach build_expr_from_rule how to build the RTL
    expression for the rule kind if it is a new behavior.
    """
    kind: str
    pins: Tuple[Tuple[str, ...], ...] = ()
    output_pins: Tuple[str, ...] = ("Y", "Z", "ZN", "X", "Q", "OUT")


GENERIC_GATE_RULES: Dict[str, CellRule] = {
    "AND": CellRule("and"),
    "NAND": CellRule("nand"),
    "OR": CellRule("or"),
    "NOR": CellRule("nor"),
    "XOR": CellRule("xor"),
    "XNOR": CellRule("xnor"),
}

PREFIX_CELL_RULES: Dict[str, CellRule] = {
    "INV": CellRule("inv", (("A", "I", "IN"),)),
    "NOT": CellRule("inv", (("A", "I", "IN"),)),
    "BUF": CellRule("buf", (("A", "I", "IN"),)),
}

EXACT_CELL_RULES: Dict[str, CellRule] = {
    "MUX2": CellRule("mux2", (("S", "S0", "SEL", "SL"), ("A", "I0", "D0"), ("B", "I1", "D1"))),
    "MX2": CellRule("mux2", (("S", "S0", "SEL", "SL"), ("A", "I0", "D0"), ("B", "I1", "D1"))),
    "MUX4": CellRule(
        "mux4",
        (("S0", "SL0"), ("S1", "SL1"), ("A", "I0", "D0"), ("B", "I1", "D1"), ("C", "I2", "D2"), ("D", "I3", "D3")),
    ),
    "MX4": CellRule(
        "mux4",
        (("S0", "SL0"), ("S1", "SL1"), ("A", "I0", "D0"), ("B", "I1", "D1"), ("C", "I2", "D2"), ("D", "I3", "D3")),
    ),
    "AOI21": CellRule("aoi21", (("A1", "A"), ("A2", "B"), ("B", "B1", "C"))),
    "AOI22": CellRule("aoi22", (("A1", "A"), ("A2", "B"), ("B1", "C"), ("B2", "D"))),
    "OAI21": CellRule("oai21", (("A1", "A"), ("A2", "B"), ("B", "B1", "C"))),
    "OAI22": CellRule("oai22", (("A1", "A"), ("A2", "B"), ("B1", "C"), ("B2", "D"))),
    "MUX2I": CellRule("mux2i", (("S", "S0", "SEL", "SL"), ("A", "I0", "D0"), ("B", "I1", "D1"))),
    "OAI221": CellRule("oai221", (("A", "A1"), ("B", "A2"), ("C", "B1"), ("D", "B2"), ("E", "C1"))),
    "AOI211": CellRule("aoi211", (("A", "A1"), ("B", "A2"), ("C", "B1"), ("D", "C1"))),
    "OAI31": CellRule("oai31", (("A", "A1"), ("B", "A2"), ("C", "A3"), ("D", "B1"))),
    "OA21": CellRule("oa21", (("A", "A1"), ("B", "A2"), ("C", "B1"))),
    "OA211": CellRule("oa211", (("A", "A1"), ("B", "A2"), ("C", "B1"), ("D", "C1"))),
    # Pad/IO buffers: the di=pad receive path is an unambiguous passthrough.
    # The drive path (do -> pad gated by en) is tri-state/inout and is not
    # modeled here; instances without a wired "di" pin stay unmapped.
    "INBUF3": CellRule("buf", (("PAD",),), output_pins=("DI",)),
    "IOBUF3": CellRule("buf", (("PAD",),), output_pins=("DI",)),
}

FF_PIN_ALIASES: Dict[str, Tuple[str, ...]] = {
    "q": ("Q",),
    "d": ("D", "DI"),
    "clock": ("CK", "CLK", "CP", "C"),
    "reset_low": ("RN", "RB", "RSTN", "RESETN", "CLR_N", "CDN", "CLRBAR"),
    "set_low": ("SN", "SETN", "PREN", "SDN", "PREBAR"),
    "reset_high": ("R", "RST", "RESET", "CLR", "CD"),
    "set_high": ("S", "SET", "PRE", "SD"),
}


def base_cell(cell: str) -> str:
    c = cell.upper()
    # Remove drive strength/suffixes such as _X1, _D2, _N, etc.
    return re.split(r"_", c)[0]


def semantic_cell(cell: str) -> str:
    c = base_cell(cell)
    if c.startswith(TEXTBOOK_VCELL_PREFIXES):
        return c[1:]
    if c.startswith("EXOR"):
        return "XOR" + c[4:]
    if c.startswith("EXNOR"):
        return "XNOR" + c[5:]
    return c


def is_dff(cell: str) -> bool:
    c = cell.upper()
    return c.startswith(DFF_PREFIXES) or c.startswith("FD")


def expr_from_net(net: str) -> Expr:
    if net in {"1'b0", "1'b1", "1'bx"}:
        return Const(net[-1])
    return Sig(net)


def port_key(ports: Dict[str, str], name: str) -> Optional[str]:
    if name in ports:
        return name
    lname = name.lower()
    for k in ports:
        if k.lower() == lname:
            return k
    return None


def first_present(ports: Dict[str, str], names: Iterable[str]) -> Optional[str]:
    for n in names:
        k = port_key(ports, n)
        if k is not None:
            return ports[k]
    return None


def input_exprs(ports: Dict[str, str], exclude: Set[str]) -> List[Expr]:
    order = [
        "A", "B", "C", "D", "A1", "A2", "A3", "A4", "B1", "B2",
        "I", "IN", "I0", "I1", "I2", "I3", "IN0", "IN1", "IN2", "IN3",
        "D0", "D1", "D2", "D3",
    ]
    seen = []
    exclude_l = {x.lower() for x in exclude}
    used = set()
    for k in order:
        pk = port_key(ports, k)
        if pk is not None and pk.lower() not in exclude_l:
            seen.append(expr_from_net(ports[pk]))
            used.add(pk.lower())
    for k in sorted(ports):
        ku = k.upper()
        if (
            k.lower() not in exclude_l
            and k.lower() not in used
            and not ku.startswith(("Y", "Z", "Q", "S", "CK", "CLK", "CP", "RN", "SN", "R", "D", "OUT", "X"))
        ):
            seen.append(expr_from_net(ports[k]))
    return seen


def rule_for_cell(cell: str) -> Optional[CellRule]:
    c = semantic_cell(cell)
    if c in EXACT_CELL_RULES:
        return EXACT_CELL_RULES[c]
    for prefix, rule in PREFIX_CELL_RULES.items():
        if c.startswith(prefix):
            return rule
    for family, rule in GENERIC_GATE_RULES.items():
        if plain_gate(c, family):
            return rule
    return None


def output_pin_for_comb(cell: str, ports: Dict[str, str]) -> Optional[str]:
    rule = rule_for_cell(cell)
    if rule is None:
        return None
    for p in rule.output_pins:
        k = port_key(ports, p)
        if k is not None:
            return k
    return None


def plain_gate(c: str, family: str) -> bool:
    return bool(re.fullmatch(rf"{family}\d*", c))


def raw_expr(text: str, *exprs: Expr) -> RawExpr:
    deps: Set[str] = set()
    for ex in exprs:
        deps |= ex.deps()
    return RawExpr(text, deps)


def build_expr_from_rule(inst: Instance, rule: CellRule, outp: str) -> Expr:
    ports = inst.ports

    def pin(idx: int) -> Expr:
        names = rule.pins[idx]
        n = first_present(ports, names)
        if n is None:
            raise ValueError(f"{inst.name}: missing pin {list(names)}")
        return expr_from_net(n)

    if rule.kind == "inv":
        return Not(pin(0)).simplify()
    if rule.kind == "buf":
        return pin(0).simplify()
    if rule.kind in {"and", "nand", "or", "nor", "xor", "xnor"}:
        op = {"and": "&", "nand": "&", "or": "|", "nor": "|", "xor": "^", "xnor": "^"}[rule.kind]
        xs = input_exprs(ports, {outp})
        ex = fold_bin(op, xs)
        if rule.kind in {"nand", "nor", "xnor"}:
            return Not(ex).simplify()
        return ex
    if rule.kind == "mux2":
        return Mux(pin(0), pin(1), pin(2)).simplify()
    if rule.kind == "mux4":
        s0, s1 = pin(0), pin(1)
        d0, d1, d2, d3 = pin(2), pin(3), pin(4), pin(5)
        lo = Mux(s0, d0, d1).simplify()
        hi = Mux(s0, d2, d3).simplify()
        return Mux(s1, lo, hi).simplify()
    if rule.kind == "aoi21":
        return Not(Bin("|", Bin("&", pin(0), pin(1)), pin(2))).simplify()
    if rule.kind == "aoi22":
        return Not(Bin("|", Bin("&", pin(0), pin(1)), Bin("&", pin(2), pin(3)))).simplify()
    if rule.kind == "oai21":
        return Not(Bin("&", Bin("|", pin(0), pin(1)), pin(2))).simplify()
    if rule.kind == "oai22":
        return Not(Bin("&", Bin("|", pin(0), pin(1)), Bin("|", pin(2), pin(3)))).simplify()
    if rule.kind == "mux2i":
        return Not(Mux(pin(0), pin(1), pin(2))).simplify()
    if rule.kind == "oai221":
        leg1 = Bin("|", pin(0), pin(1))
        leg2 = Bin("|", pin(2), pin(3))
        return Not(Bin("&", Bin("&", leg1, leg2), pin(4))).simplify()
    if rule.kind == "aoi211":
        leg1 = Bin("&", pin(0), pin(1))
        return Not(Bin("|", Bin("|", leg1, pin(2)), pin(3))).simplify()
    if rule.kind == "oai31":
        leg1 = Bin("|", Bin("|", pin(0), pin(1)), pin(2))
        return Not(Bin("&", leg1, pin(3))).simplify()
    if rule.kind == "oa21":
        return Bin("&", Bin("|", pin(0), pin(1)), pin(2)).simplify()
    if rule.kind == "oa211":
        return Bin("&", Bin("&", Bin("|", pin(0), pin(1)), pin(2)), pin(3)).simplify()
    raise ValueError(f"{inst.name}: unsupported semantic rule {rule.kind}")


def comb_expr(inst: Instance) -> Optional[Tuple[str, Expr]]:
    rule = rule_for_cell(inst.cell)
    if rule is None:
        return None
    outp = output_pin_for_comb(inst.cell, inst.ports)
    if outp is None:
        return None
    try:
        return inst.ports[outp], build_expr_from_rule(inst, rule, outp)
    except Exception as e:
        raise ValueError(f"Cannot interpret cell {inst.cell} {inst.name}: {e}")

@dataclass
class FF:
    q: str
    d: str
    clk: str
    rst: Optional[str] = None
    rst_active: Optional[str] = None  # low/high
    rst_value: Optional[str] = None   # 0/1
    cell: str = ""
    inst: str = ""


def parse_ff(inst: Instance) -> Optional[FF]:
    if not is_dff(inst.cell):
        return None
    p = inst.ports
    q = first_present(p, FF_PIN_ALIASES["q"])
    d = first_present(p, FF_PIN_ALIASES["d"])
    clk = first_present(p, FF_PIN_ALIASES["clock"])
    if not q or not d or not clk:
        return None
    rst = None; rst_active = None; rst_value = None
    # Common active-low reset/set pins.
    for rn in FF_PIN_ALIASES["reset_low"]:
        k = port_key(p, rn)
        if k is not None and p[k] != "1'b1":
            rst = p[k]; rst_active = "low"; rst_value = "0"
    for sn in FF_PIN_ALIASES["set_low"]:
        k = port_key(p, sn)
        if k is not None and p[k] != "1'b1":
            # Prefer reset if both exist; this baseline handles one async control cleanly.
            if rst is None:
                rst = p[k]; rst_active = "low"; rst_value = "1"
    # Common active-high reset/set pins.
    for r in FF_PIN_ALIASES["reset_high"]:
        k = port_key(p, r)
        if k is not None:
            rst = p[k]; rst_active = "high"; rst_value = "0"
    for s in FF_PIN_ALIASES["set_high"]:
        # Avoid confusing mux select S on non-FF; only here inside FF.
        k = port_key(p, s)
        if k is not None and rst is None:
            rst = p[k]; rst_active = "high"; rst_value = "1"
    return FF(q=q, d=d, clk=clk, rst=rst, rst_active=rst_active, rst_value=rst_value, cell=inst.cell, inst=inst.name)

# -----------------------------------------------------------------------------
# Recovery
# -----------------------------------------------------------------------------

@dataclass
class Recovery:
    nl: Netlist
    comb: Dict[str, Expr]
    ffs: List[FF]
    ff_qs: Set[str]
    expanded: Dict[str, Expr]
    unmapped: List[Instance]


def recover(nl: Netlist) -> Recovery:
    comb: Dict[str, Expr] = {}
    ffs: List[FF] = []
    unmapped: List[Instance] = []
    for inst in nl.instances:
        ff = parse_ff(inst)
        if ff:
            ffs.append(ff)
            continue
        ce = comb_expr(inst)
        if ce:
            out, ex = ce
            comb[out] = ex
        else:
            unmapped.append(inst)
    ff_qs = {ff.q for ff in ffs}
    expanded: Dict[str, Expr] = {}

    def expand_expr(e: Expr, stack: Tuple[str, ...] = ()) -> Expr:
        if isinstance(e, Sig):
            return expand_net(e.name, stack)
        if isinstance(e, Const): return e
        if isinstance(e, Not): return Not(expand_expr(e.x, stack)).simplify()
        if isinstance(e, Bin): return Bin(e.op, expand_expr(e.a, stack), expand_expr(e.b, stack)).simplify()
        if isinstance(e, Mux): return Mux(expand_expr(e.sel, stack), expand_expr(e.a, stack), expand_expr(e.b, stack)).simplify()
        return e

    def expand_net(net: str, stack: Tuple[str, ...] = ()) -> Expr:
        if net in {"1'b0", "1'b1", "1'bx"}:
            return expr_from_net(net)
        if net in ff_qs:
            return Sig(net)
        if net in expanded:
            return expanded[net]
        if net in stack:
            return Sig(net)
        if net in comb:
            ex = expand_expr(comb[net], stack + (net,)).simplify()
            expanded[net] = ex
            return ex
        return Sig(net)

    # Force expansion for D inputs and primary outputs.
    for ff in ffs:
        expanded[ff.d] = expand_net(ff.d)
    for p, d in nl.decls.items():
        if d.direction == "output":
            for bit in d.bits(p):
                expanded[bit] = expand_net(bit)
    return Recovery(nl, comb, ffs, ff_qs, expanded, unmapped)

# -----------------------------------------------------------------------------
# Graph IR emission
# -----------------------------------------------------------------------------

def output_pins_for_instance(inst: Instance) -> Set[str]:
    out_pins: Set[str] = set()
    ff = parse_ff(inst)
    if ff:
        for pname in ["Q", "QB", "QN"]:
            k = port_key(inst.ports, pname)
            if k is not None:
                out_pins.add(k)
        return out_pins

    outp = output_pin_for_comb(inst.cell, inst.ports)
    if outp is not None:
        out_pins.add(outp)
        return out_pins

    # Fallback for graph analysis only. This does not imply the cell is
    # semantically recovered; it just preserves likely driver edges for unknown
    # cells such as pad cells or custom generated modules.
    for pname in inst.ports:
        if pname.upper() in OUTPUT_PINS:
            out_pins.add(pname)
    return out_pins


def instance_kind(inst: Instance) -> str:
    if parse_ff(inst):
        return "ff"
    rule = rule_for_cell(inst.cell)
    if rule is not None:
        return rule.kind
    return "unmapped"


def graph_sccs(node_keys: Iterable[str], edge_pairs: Iterable[Tuple[str, str]]) -> List[List[str]]:
    adjacency: Dict[str, List[str]] = {k: [] for k in node_keys}
    for src, dst in edge_pairs:
        adjacency.setdefault(src, []).append(dst)
        adjacency.setdefault(dst, [])

    index = 0
    stack: List[str] = []
    on_stack: Set[str] = set()
    indices: Dict[str, int] = {}
    lowlink: Dict[str, int] = {}
    comps: List[List[str]] = []

    def strongconnect(v: str) -> None:
        nonlocal index
        indices[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)

        for w in adjacency.get(v, []):
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])

        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                comps.append(sorted(comp))

    for v in sorted(adjacency):
        if v not in indices:
            strongconnect(v)
    return sorted(comps, key=lambda c: (-len(c), c[0]))


def extract_cones(rec: Recovery, max_cones: int = 200, max_nodes: int = 500) -> List[dict]:
    nl = rec.nl
    port_bits: Set[str] = set()
    primary_inputs: Set[str] = set()
    for name, decl in nl.decls.items():
        bits = set(decl.bits(name))
        port_bits |= bits
        if decl.direction == "input":
            primary_inputs |= bits

    driver_by_net: Dict[str, Instance] = {}
    input_nets_by_inst: Dict[str, List[str]] = {}
    output_nets_by_inst: Dict[str, List[str]] = {}
    inst_by_name = {inst.name: inst for inst in nl.instances}
    for inst in nl.instances:
        out_pins = output_pins_for_instance(inst)
        ins = []
        outs = []
        for pname, net in inst.ports.items():
            if net in {"", "1'b0", "1'b1", "1'bx"}:
                continue
            if pname in out_pins:
                driver_by_net[net] = inst
                outs.append(net)
            else:
                ins.append(net)
        input_nets_by_inst[inst.name] = ins
        output_nets_by_inst[inst.name] = outs

    targets = []
    for pname, decl in nl.decls.items():
        if decl.direction == "output":
            for bit in decl.bits(pname):
                targets.append(("output", bit))
    for ff in rec.ffs:
        targets.append(("ff_d", ff.d))

    cones = []
    for target_kind, target_net in targets[:max_cones]:
        seen_insts: Set[str] = set()
        boundary_nets: Set[str] = set()
        unmapped_insts: Set[str] = set()
        stack = [target_net]
        truncated = False

        while stack:
            net = stack.pop()
            if net in {"1'b0", "1'b1", "1'bx"}:
                continue
            if net in primary_inputs or net in rec.ff_qs:
                boundary_nets.add(net)
                continue
            inst = driver_by_net.get(net)
            if inst is None:
                boundary_nets.add(net)
                continue
            if inst.name in seen_insts:
                continue
            seen_insts.add(inst.name)
            if instance_kind(inst) == "unmapped":
                unmapped_insts.add(inst.name)
            if len(seen_insts) > max_nodes:
                truncated = True
                break
            stack.extend(input_nets_by_inst.get(inst.name, []))

        cells: Dict[str, int] = {}
        kinds: Dict[str, int] = {}
        for iname in seen_insts:
            inst = inst_by_name[iname]
            cells[inst.cell] = cells.get(inst.cell, 0) + 1
            kind = instance_kind(inst)
            kinds[kind] = kinds.get(kind, 0) + 1

        cones.append({
            "target": target_net,
            "target_kind": target_kind,
            "instance_count": len(seen_insts),
            "boundary_net_count": len(boundary_nets),
            "boundary_nets": sorted(boundary_nets)[:100],
            "unmapped_instance_count": len(unmapped_insts),
            "truncated": truncated,
            "cell_histogram": dict(sorted(cells.items(), key=lambda kv: (-kv[1], kv[0]))),
            "kind_histogram": dict(sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0]))),
        })

    return cones


def build_graph_ir(rec: Recovery) -> dict:
    nl = rec.nl
    primary_inputs = set()
    primary_outputs = set()
    primary_inouts = set()
    for name, decl in nl.decls.items():
        bits = set(decl.bits(name))
        if decl.direction == "input":
            primary_inputs |= bits
        elif decl.direction == "output":
            primary_outputs |= bits
        elif decl.direction == "inout":
            primary_inouts |= bits

    net_to_driver: Dict[str, List[str]] = {}
    net_to_loads: Dict[str, List[str]] = {}
    nodes = []
    edges = []
    node_keys: Set[str] = set()
    edge_pairs: List[Tuple[str, str]] = []

    for inst in nl.instances:
        out_pins = output_pins_for_instance(inst)
        rule = rule_for_cell(inst.cell)
        ff = parse_ff(inst)
        inst_key = f"inst:{inst.name}"
        node_keys.add(inst_key)
        nodes.append({
            "id": inst.name,
            "key": inst_key,
            "type": "instance",
            "cell": inst.cell,
            "base_cell": base_cell(inst.cell),
            "semantic_cell": semantic_cell(inst.cell),
            "kind": instance_kind(inst),
            "mapped": bool(rule or ff),
            "ports": inst.ports,
        })
        for pname, net in inst.ports.items():
            if net in {"", "1'b0", "1'b1", "1'bx"}:
                continue
            net_key = f"net:{net}"
            node_keys.add(net_key)
            if pname in out_pins:
                net_to_driver.setdefault(net, []).append(inst.name)
                edge_pairs.append((inst_key, net_key))
                edges.append({
                    "src": inst.name, "dst": net, "src_key": inst_key, "dst_key": net_key,
                    "net": net, "pin": pname, "dir": "driver",
                })
            else:
                net_to_loads.setdefault(net, []).append(inst.name)
                edge_pairs.append((net_key, inst_key))
                edges.append({
                    "src": net, "dst": inst.name, "src_key": net_key, "dst_key": inst_key,
                    "net": net, "pin": pname, "dir": "load",
                })

    all_nets = set(net_to_driver) | set(net_to_loads) | primary_inputs | primary_outputs | primary_inouts
    net_nodes = []
    for net in sorted(all_nets):
        net_key = f"net:{net}"
        node_keys.add(net_key)
        direction = "internal"
        if net in primary_inputs:
            direction = "input"
        elif net in primary_outputs:
            direction = "output"
        elif net in primary_inouts:
            direction = "inout"
        net_nodes.append({
            "id": net,
            "key": net_key,
            "type": "net",
            "direction": direction,
            "drivers": net_to_driver.get(net, []),
            "loads": net_to_loads.get(net, []),
            "fanout": len(net_to_loads.get(net, [])),
            "fanin": len(net_to_driver.get(net, [])),
        })

    cells: Dict[str, int] = {}
    kinds: Dict[str, int] = {}
    for inst in nl.instances:
        cells[inst.cell] = cells.get(inst.cell, 0) + 1
        kind = instance_kind(inst)
        kinds[kind] = kinds.get(kind, 0) + 1

    return {
        "schema": "netlist2rtl.graph_ir.v1",
        "source_module": nl.module,
        "summary": {
            "instances": len(nl.instances),
            "nets": len(net_nodes),
            "edges": len(edges),
            "cell_histogram": dict(sorted(cells.items(), key=lambda kv: (-kv[1], kv[0]))),
            "kind_histogram": dict(sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0]))),
        },
        "analysis": {
            "sccs": [
                {"size": len(comp), "nodes": comp[:100]}
                for comp in graph_sccs(node_keys, edge_pairs)[:100]
            ],
            "high_fanout_nets": sorted(
                [
                    {"net": net, "fanout": len(loads)}
                    for net, loads in net_to_loads.items()
                    if len(loads) >= 8
                ],
                key=lambda x: (-x["fanout"], x["net"]),
            )[:100],
            "cones": extract_cones(rec),
        },
        "nodes": nodes + net_nodes,
        "edges": edges,
        "notes": [
            "This graph IR is intended for structural analysis and future GNN/AIG/BDD pipelines.",
            "Edges for unmapped cells use best-effort output-pin inference and should be validated with a cell library.",
        ],
    }

# -----------------------------------------------------------------------------
# AIG emission for small recovered cones
# -----------------------------------------------------------------------------

def expr_node_count(e: Expr) -> int:
    if isinstance(e, (Const, Sig)):
        return 1
    if isinstance(e, Not):
        return 1 + expr_node_count(e.x)
    if isinstance(e, Bin):
        return 1 + expr_node_count(e.a) + expr_node_count(e.b)
    if isinstance(e, Mux):
        return 1 + expr_node_count(e.sel) + expr_node_count(e.a) + expr_node_count(e.b)
    return 1


class AigBuilder:
    def __init__(self) -> None:
        self.nodes: List[dict] = [{"id": "const0", "type": "const", "value": "0"}]
        self.input_ids: Dict[str, str] = {}
        self.and_cache: Dict[Tuple[Tuple[str, bool], Tuple[str, bool]], str] = {}
        self.next_input = 0
        self.next_and = 0

    @staticmethod
    def inv(ref: dict) -> dict:
        return {"id": ref["id"], "inv": not ref.get("inv", False)}

    def const(self, value: str) -> dict:
        if value == "0":
            return {"id": "const0", "inv": False}
        if value == "1":
            return {"id": "const0", "inv": True}
        name = f"unknown_{len(self.nodes)}"
        self.nodes.append({"id": name, "type": "unknown_const", "value": value})
        return {"id": name, "inv": False}

    def input(self, name: str) -> dict:
        if name not in self.input_ids:
            iid = f"i{self.next_input}"
            self.next_input += 1
            self.input_ids[name] = iid
            self.nodes.append({"id": iid, "type": "input", "name": name})
        return {"id": self.input_ids[name], "inv": False}

    def aig_and(self, a: dict, b: dict) -> dict:
        ka = (a["id"], bool(a.get("inv", False)))
        kb = (b["id"], bool(b.get("inv", False)))
        key = tuple(sorted([ka, kb]))
        if key not in self.and_cache:
            aid = f"a{self.next_and}"
            self.next_and += 1
            self.and_cache[key] = aid
            self.nodes.append({
                "id": aid,
                "type": "and",
                "a": {"id": key[0][0], "inv": key[0][1]},
                "b": {"id": key[1][0], "inv": key[1][1]},
            })
        return {"id": self.and_cache[key], "inv": False}

    def aig_or(self, a: dict, b: dict) -> dict:
        return self.inv(self.aig_and(self.inv(a), self.inv(b)))

    def aig_xor(self, a: dict, b: dict) -> dict:
        left = self.aig_and(a, self.inv(b))
        right = self.aig_and(self.inv(a), b)
        return self.aig_or(left, right)

    def aig_mux(self, sel: dict, zero: dict, one: dict) -> dict:
        return self.aig_or(self.aig_and(self.inv(sel), zero), self.aig_and(sel, one))

    def build(self, e: Expr) -> dict:
        if isinstance(e, Const):
            return self.const(e.val)
        if isinstance(e, Sig):
            return self.input(e.name)
        if isinstance(e, Not):
            return self.inv(self.build(e.x))
        if isinstance(e, Bin):
            a = self.build(e.a)
            b = self.build(e.b)
            if e.op == "&":
                return self.aig_and(a, b)
            if e.op == "|":
                return self.aig_or(a, b)
            if e.op == "^":
                return self.aig_xor(a, b)
        if isinstance(e, Mux):
            return self.aig_mux(self.build(e.sel), self.build(e.a), self.build(e.b))
        return self.input(e.verilog())


def emit_aig_ir(rec: Recovery, max_expr_nodes: int = 300) -> dict:
    nl = rec.nl
    targets = []
    for pname, decl in nl.decls.items():
        if decl.direction == "output":
            for bit in decl.bits(pname):
                if bit not in rec.ff_qs:
                    targets.append(("output", bit, rec.expanded.get(bit, Sig(bit)).simplify()))
    for ff in rec.ffs:
        targets.append(("ff_d", ff.q, rec.expanded.get(ff.d, Sig(ff.d)).simplify()))

    cones = []
    skipped = []
    for kind, name, expr in targets:
        size = expr_node_count(expr)
        if size > max_expr_nodes:
            skipped.append({"target": name, "target_kind": kind, "reason": "expr_too_large", "expr_nodes": size})
            continue
        builder = AigBuilder()
        out_ref = builder.build(expr)
        cones.append({
            "target": name,
            "target_kind": kind,
            "expr_nodes": size,
            "expr": expr.verilog(),
            "output": out_ref,
            "nodes": builder.nodes,
        })

    return {
        "schema": "netlist2rtl.aig_ir.v1",
        "source_module": nl.module,
        "max_expr_nodes": max_expr_nodes,
        "cone_count": len(cones),
        "skipped_count": len(skipped),
        "cones": cones,
        "skipped": skipped,
        "notes": [
            "AIGs are emitted for recovered Boolean expressions only.",
            "Unmapped cells and large structural regions need graph/hierarchy recovery before AIG conversion.",
        ],
    }

# -----------------------------------------------------------------------------
# RTL emission
# -----------------------------------------------------------------------------

def group_bits(names: Iterable[str]) -> Dict[str, Set[int]]:
    groups: Dict[str, Set[int]] = {}
    scalar_index = -1
    for n in names:
        m = re.match(r"(.+)\[(\d+)\]$", n)
        if m:
            base, idx = m.group(1), int(m.group(2))
            groups.setdefault(base, set()).add(idx)
        else:
            groups.setdefault(n, set()).add(scalar_index)
    return groups


def decl_line(kind: str, name: str, decl: SignalDecl, as_reg: bool = False) -> str:
    regword = " reg " if as_reg else " wire "
    vname = verilog_signal_name(name)
    if decl.width == 1:
        return f"    {kind}{regword}{vname}"
    return f"    {kind}{regword}[{decl.msb}:{decl.lsb}] {vname}"


def emit_rtl(rec: Recovery, out_module: Optional[str] = None) -> str:
    nl = rec.nl
    mod = out_module or f"recovered_{nl.module}"
    port_decls = []
    output_reg_ports: Set[str] = set()
    for pname, d in nl.decls.items():
        if d.direction != "output":
            continue
        bits = set(d.bits(pname))
        if bits & rec.ff_qs:
            output_reg_ports.add(pname)

    for p in nl.ports:
        d = nl.decls.get(p)
        if not d:
            continue
        if d.direction == "input":
            port_decls.append(decl_line("input", p, d, False))
        elif d.direction == "output":
            port_decls.append(decl_line("output", p, d, p in output_reg_ports))
        elif d.direction == "inout":
            port_decls.append(decl_line("inout", p, d, False))

    lines = []
    lines.append("// Auto-generated by netlist2rtl.py")
    lines.append("// This is direct recovered RTL. Run equivalence checking before trusting it.")
    lines.append(f"module {mod} (")
    lines.append(",\n".join(port_decls))
    lines.append(");\n")

    # Internal registers from DFF Qs that are not output ports.
    port_bits = set()
    for p, d in nl.decls.items():
        if d.direction in {"input", "output", "inout"}:
            port_bits.update(d.bits(p))
    internal_qs = [q for q in sorted(rec.ff_qs) if q not in port_bits]
    for base, idxs in sorted(group_bits(internal_qs).items()):
        if -1 in idxs:
            lines.append(f"    reg {verilog_signal_name(base)};")
        else:
            lines.append(f"    reg [{max(idxs)}:{min(idxs)}] {verilog_signal_name(base)};")
    if internal_qs:
        lines.append("")

    referenced_internal: Set[str] = set()
    for pname, d in nl.decls.items():
        if d.direction == "output":
            for bit in d.bits(pname):
                referenced_internal |= rec.expanded.get(bit, Sig(bit)).deps()
    for ff in rec.ffs:
        referenced_internal |= rec.expanded.get(ff.d, Sig(ff.d)).deps()
        referenced_internal.add(ff.clk)
        if ff.rst:
            referenced_internal.add(ff.rst)
    referenced_internal -= port_bits
    referenced_internal -= rec.ff_qs
    referenced_internal = {
        n for n in referenced_internal
        if n not in {"1'b0", "1'b1", "1'bx"} and not n.startswith("1'")
    }
    for base, idxs in sorted(group_bits(referenced_internal).items()):
        if base in nl.decls and nl.decls[base].direction in {"input", "output", "inout"}:
            continue
        if -1 in idxs:
            lines.append(f"    wire {verilog_signal_name(base)};")
        else:
            lines.append(f"    wire [{max(idxs)}:{min(idxs)}] {verilog_signal_name(base)};")
    if referenced_internal:
        lines.append("")

    # Combinational output assignments for non-registered outputs.
    for pname, d in nl.decls.items():
        if d.direction != "output" or pname in output_reg_ports:
            continue
        for bit in d.bits(pname):
            ex = rec.expanded.get(bit, Sig(bit)).simplify()
            if d.width == 1:
                lines.append(f"    assign {verilog_signal_name(pname)} = {ex.verilog()};")
            else:
                idx = re.search(r"\[(\d+)\]$", bit).group(1)
                lines.append(f"    assign {verilog_signal_name(pname)}[{idx}] = {ex.verilog()};")
    if any(d.direction == "output" and p not in output_reg_ports for p, d in nl.decls.items()):
        lines.append("")

    # Group FFs by clock/reset style.
    groups: Dict[Tuple[str, Optional[str], Optional[str], Optional[str]], List[FF]] = {}
    for ff in rec.ffs:
        groups.setdefault((ff.clk, ff.rst, ff.rst_active, ff.rst_value), []).append(ff)

    for (clk, rst, rst_active, rst_value), ffs in groups.items():
        sens = f"posedge {verilog_signal_name(clk)}"
        if rst:
            edge = "negedge" if rst_active == "low" else "posedge"
            sens += f" or {edge} {verilog_signal_name(rst)}"
        lines.append(f"    always @({sens}) begin")
        if rst:
            vrst = verilog_signal_name(rst)
            cond = f"!{vrst}" if rst_active == "low" else vrst
            lines.append(f"        if ({cond}) begin")
            for ff in sorted(ffs, key=lambda x: x.q):
                lines.append(f"            {verilog_signal_name(ff.q)} <= 1'b{rst_value};")
            lines.append("        end else begin")
            for ff in sorted(ffs, key=lambda x: x.q):
                ex = rec.expanded.get(ff.d, Sig(ff.d)).simplify()
                lines.append(f"            {verilog_signal_name(ff.q)} <= {ex.verilog()};")
            lines.append("        end")
        else:
            for ff in sorted(ffs, key=lambda x: x.q):
                ex = rec.expanded.get(ff.d, Sig(ff.d)).simplify()
                lines.append(f"        {verilog_signal_name(ff.q)} <= {ex.verilog()};")
        lines.append("    end\n")

    lines.append("endmodule")
    return "\n".join(lines) + "\n"


def emit_ir(rec: Recovery) -> dict:
    nl = rec.nl
    def count_by_cell(insts: Iterable[Instance]) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for inst in insts:
            counts[inst.cell] = counts.get(inst.cell, 0) + 1
        return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))

    ff_insts = {ff.inst for ff in rec.ffs}
    mapped_comb_insts = []
    for inst in nl.instances:
        if inst.name in ff_insts:
            continue
        outp = output_pin_for_comb(inst.cell, inst.ports)
        if outp is not None and inst.ports.get(outp) in rec.comb:
            mapped_comb_insts.append(inst)

    drivers: Dict[str, List[str]] = {}
    loads: Dict[str, int] = {}
    for inst in nl.instances:
        out_pins = output_pins_for_instance(inst)
        for pname, net in inst.ports.items():
            if pname in out_pins:
                drivers.setdefault(net, []).append(f"{inst.name}.{pname}:{inst.cell}")
            elif net not in {"", "1'b0", "1'b1", "1'bx"}:
                loads[net] = loads.get(net, 0) + 1

    multi_driver_nets = {net: ds for net, ds in drivers.items() if len(ds) > 1}
    floating_decl_bits = []
    for name, decl in nl.decls.items():
        if decl.direction in {"output", "inout"}:
            for bit in decl.bits(name):
                if bit not in drivers and name not in drivers:
                    floating_decl_bits.append(bit)

    reg_groups = []
    for base, idxs in sorted(group_bits(rec.ff_qs).items()):
        if -1 in idxs:
            reg_groups.append({"name": base, "width": 1, "bits": [base]})
        else:
            reg_groups.append({"name": base, "width": max(idxs)-min(idxs)+1, "range": [max(idxs), min(idxs)]})
    ff_entries = []
    for ff in sorted(rec.ffs, key=lambda f: f.q):
        ex = rec.expanded.get(ff.d, Sig(ff.d)).simplify()
        ff_entries.append({
            "q": ff.q, "d_net": ff.d, "clock": ff.clk,
            "async_reset": None if not ff.rst else {"signal": ff.rst, "active": ff.rst_active, "value": ff.rst_value},
            "next_expr": ex.verilog(), "cell": ff.cell, "instance": ff.inst
        })
    outputs = []
    for pname, d in nl.decls.items():
        if d.direction == "output":
            for bit in d.bits(pname):
                if bit not in rec.ff_qs:
                    outputs.append({"signal": bit, "expr": rec.expanded.get(bit, Sig(bit)).simplify().verilog()})
    return {
        "source_module": nl.module,
        "ports": nl.ports,
        "register_groups": reg_groups,
        "flipflops": ff_entries,
        "combinational_outputs": outputs,
        "coverage": {
            "instances": len(nl.instances),
            "mapped_comb": len(mapped_comb_insts),
            "mapped_ffs": len(rec.ffs),
            "unmapped": len(rec.unmapped),
            "mapped_comb_by_cell": count_by_cell(mapped_comb_insts),
            "ff_by_cell": count_by_cell([inst for inst in nl.instances if inst.name in ff_insts]),
            "unmapped_by_cell": count_by_cell(rec.unmapped),
        },
        "net_graph_summary": {
            "driver_nets": len(drivers),
            "load_nets": len(loads),
            "multi_driver_nets": {k: v for k, v in sorted(multi_driver_nets.items())[:50]},
            "floating_output_or_inout_bits": floating_decl_bits[:100],
            "full_graph_ir": "Use --graph-ir <path> to emit instance/net nodes and driver/load edges.",
        },
        "supported_cell_note": "Common INV/BUF/plain AND/NAND/OR/NOR/XOR/XNOR, MUX2/MUX4, AOI21/AOI22/OAI21/OAI22 and DFF variants. IR coverage lists unmapped cells for graph/library expansion."
    }


def main():
    ap = argparse.ArgumentParser(description="Baseline standard-cell netlist to RTL recovery tool")
    ap.add_argument("--netlist", required=True, type=Path)
    ap.add_argument("--module", default=None)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--ir", default=None, type=Path)
    ap.add_argument("--graph-ir", default=None, type=Path)
    ap.add_argument("--aig-ir", default=None, type=Path)
    ap.add_argument("--aig-max-expr-nodes", default=300, type=int)
    ap.add_argument("--out-module", default=None)
    args = ap.parse_args()
    nl = parse_netlist(args.netlist, args.module)
    rec = recover(nl)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(emit_rtl(rec, args.out_module))
    if args.ir:
        args.ir.parent.mkdir(parents=True, exist_ok=True)
        args.ir.write_text(json.dumps(emit_ir(rec), indent=2))
    if args.graph_ir:
        args.graph_ir.parent.mkdir(parents=True, exist_ok=True)
        args.graph_ir.write_text(json.dumps(build_graph_ir(rec), indent=2))
    if args.aig_ir:
        args.aig_ir.parent.mkdir(parents=True, exist_ok=True)
        args.aig_ir.write_text(json.dumps(emit_aig_ir(rec, args.aig_max_expr_nodes), indent=2))
    print(f"Recovered RTL written to {args.out}")
    print(f"Instances: {len(nl.instances)} | FFs: {len(rec.ffs)} | comb drivers: {len(rec.comb)}")

if __name__ == "__main__":
    main()
