"""Day 1 module 9 (Nand2Tetris ch.1): build every basic gate from NAND only,
verify full truth tables. Then Mux/DMux multi-bit variants."""
def nand(a, b): return 0 if (a and b) else 1
def NOT(a): return nand(a, a)
def AND(a, b): return NOT(nand(a, b))
def OR(a, b): return nand(NOT(a), NOT(b))          # De Morgan
def XOR(a, b): return AND(OR(a, b), nand(a, b))
def MUX(a, b, sel): return OR(AND(a, NOT(sel)), AND(b, sel))
def DMUX(inp, sel): return (AND(inp, NOT(sel)), AND(inp, sel))

checks = []
def chk(name, cond): checks.append((name, bool(cond)))
bits = [(0,0),(0,1),(1,0),(1,1)]
chk("NOT truth table", [NOT(a) for a in (0,1)] == [1,0])
chk("AND truth table", [AND(a,b) for a,b in bits] == [0,0,0,1])
chk("OR truth table", [OR(a,b) for a,b in bits] == [0,1,1,1])
chk("XOR truth table", [XOR(a,b) for a,b in bits] == [0,1,1,0])
chk("MUX sel picks a/b", all(MUX(a,b,0)==a and MUX(a,b,1)==b for a,b in bits))
chk("DMUX routes to one output", all(DMUX(i,0)==(i,0) and DMUX(i,1)==(0,i) for i in (0,1)))
# De Morgan + distributivity sanity (Boolean algebra laws via gates)
chk("De Morgan NOT(a AND b)=NOTa OR NOTb",
    all(NOT(AND(a,b)) == OR(NOT(a),NOT(b)) for a,b in bits))
chk("XOR = a!=b, XNOR via NOT(XOR)",
    all(XOR(a,b)==(a^b) and NOT(XOR(a,b))==int(a==b) for a,b in bits))

# Multi-bit: 16-bit NOT/AND/OR, Mux16, Or8Way, Mux4Way16, Mux8Way16, DMux4Way/8Way
def NOT16(x): return [NOT(b) for b in x]
def AND16(x, y): return [AND(a,b) for a,b in zip(x,y)]
def OR16(x, y): return [OR(a,b) for a,b in zip(x,y)]
def MUX16(x, y, sel): return [MUX(a,b,sel) for a,b in zip(x,y)]
def OR8WAY(x):
    r = 0
    for b in x: r = OR(r, b)
    return r
def MUX4WAY16(a,b,c,d,sel):  # sel = [s1,s0]
    return MUX16(MUX16(a,b,sel[1]), MUX16(c,d,sel[1]), sel[0])
def MUX8WAY16(xs, sel):      # sel = [s2,s1,s0]
    lo = MUX4WAY16(xs[0],xs[1],xs[2],xs[3], sel[1:])
    hi = MUX4WAY16(xs[4],xs[5],xs[6],xs[7], sel[1:])
    return MUX16(lo, hi, sel[0])
def DMUX4WAY(inp, sel):
    lo, hi = DMUX(inp, sel[0])
    a, b = DMUX(lo, sel[1]); c, d = DMUX(hi, sel[1])
    return a, b, c, d
def DMUX8WAY(inp, sel):
    lo, hi = DMUX(inp, sel[0])
    return DMUX4WAY(lo, sel[1:]) + DMUX4WAY(hi, sel[1:])

def to_bits(v, n=16): return [(v >> (n-1-i)) & 1 for i in range(n)]
def to_int(x):
    r = 0
    for b in x: r = (r << 1) | b
    return r
import random; random.seed(9)
ok = True
for _ in range(200):
    x, y = random.randint(0, 65535), random.randint(0, 65535)
    ok &= to_int(NOT16(to_bits(x))) == (~x & 0xFFFF)
    ok &= to_int(AND16(to_bits(x), to_bits(y))) == (x & y)
    ok &= to_int(OR16(to_bits(x), to_bits(y))) == (x | y)
    ok &= to_int(MUX16(to_bits(x), to_bits(y), 0)) == x
    ok &= to_int(MUX16(to_bits(x), to_bits(y), 1)) == y
chk("16-bit gates x200 random", ok)
chk("Or8Way", OR8WAY([0]*8)==0 and all(OR8WAY([int(i==k) for i in range(8)])==1 for k in range(8)))
vals = [random.randint(0,65535) for _ in range(8)]
chk("Mux4Way16 all sels", all(to_int(MUX4WAY16(*[to_bits(v) for v in vals[:4]], [(s>>1)&1, s&1]))==vals[s] for s in range(4)))
chk("Mux8Way16 all sels", all(to_int(MUX8WAY16([to_bits(v) for v in vals], [(s>>2)&1,(s>>1)&1,s&1]))==vals[s] for s in range(8)))
chk("DMux4Way all sels", all(DMUX4WAY(1, [(s>>1)&1, s&1]) == tuple(int(i==s) for i in range(4)) for s in range(4)))
chk("DMux8Way all sels", all(DMUX8WAY(1, [(s>>2)&1,(s>>1)&1,s&1]) == tuple(int(i==s) for i in range(8)) for s in range(8)))

for name, ok in checks: print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} checks passed")
assert all(ok for _, ok in checks)
