"""Day03 Module9: sequential logic. DFF -> Bit -> Register16 -> RAM hierarchy -> PC.
Clock semantics: out(t) = stored state; load writes take effect next tick.
"""
import random

class DFF:
    def __init__(self): self.state=0
    def tick(self,in_):
        out=self.state; self.state=in_&1; return out

class Bit:
    """Bit = Mux(out, in, load) feeding DFF."""
    def __init__(self): self.dff=DFF()
    def tick(self,in_,load):
        nxt=in_ if load else self.dff.state
        return self.dff.tick(nxt)
    @property
    def out(self): return self.dff.state

class Register16:
    def __init__(self): self.bits=[Bit() for _ in range(16)]
    def tick(self,in_,load):
        old=self.out
        for i,b in enumerate(self.bits): b.tick((in_>>i)&1,load)
        return old
    @property
    def out(self): return sum(b.out<<i for i,b in enumerate(self.bits))

class RAM:
    """Generic RAM of 2^k registers built as tree of smaller RAMs (like RAM8..RAM16K)."""
    def __init__(self,k):
        self.k=k
        if k==0: self.reg=Register16()
        else: self.lo=RAM(k-1); self.hi=RAM(k-1)
    def tick(self,in_,load,addr):
        if self.k==0: return self.reg.tick(in_,load)
        msb=(addr>>(self.k-1))&1; rest=addr&((1<<(self.k-1))-1)
        # both halves tick (clock is global); load gated to selected half
        lo_old=self.lo.tick(in_,load and not msb,rest)
        hi_old=self.hi.tick(in_,load and msb,rest)
        return hi_old if msb else lo_old
    def peek(self,addr):
        if self.k==0: return self.reg.out
        msb=(addr>>(self.k-1))&1; rest=addr&((1<<(self.k-1))-1)
        return (self.hi if msb else self.lo).peek(rest)

class PC:
    """reset > load > inc > hold, 16-bit wraparound."""
    def __init__(self): self.reg=Register16()
    def tick(self,in_,load,inc,reset):
        old=self.reg.out
        if reset: nxt=0
        elif load: nxt=in_&0xFFFF
        elif inc: nxt=(old+1)&0xFFFF
        else: nxt=old
        self.reg.tick(nxt,1)
        return old
    @property
    def out(self): return self.reg.out

def main():
    checks=[]
    def ck(name,cond): checks.append((name,bool(cond)))
    rng=random.Random(55)
    #1 DFF delays one tick
    d=DFF(); seq=[d.tick(x) for x in (1,1,0,1,0)]
    ck("dff delay", seq==[0,1,1,0,1])
    #2 Bit load/hold
    b=Bit(); b.tick(1,1); ck("bit load1", b.out==1)
    b.tick(0,0); b.tick(0,0); ck("bit hold", b.out==1)
    b.tick(0,1); ck("bit load0", b.out==0)
    #3 Register16 write/read/hold, old value returned on write tick
    r=Register16(); old=r.tick(0xBEEF,1)
    ck("reg write old0", old==0 and r.out==0xBEEF)
    r.tick(0x1234,0); ck("reg hold", r.out==0xBEEF)
    old=r.tick(0x00FF,1); ck("reg overwrite", old==0xBEEF and r.out==0x00FF)
    #4 RAM8 write all, read back, neighbours untouched
    ram=RAM(3)
    for a in range(8): ram.tick(100+a,1,a)
    ck("ram8 readback", all(ram.peek(a)==100+a for a in range(8)))
    ram.tick(999,1,3)
    ck("ram8 isolate", ram.peek(3)==999 and ram.peek(2)==102 and ram.peek(4)==104)
    #5 RAM64 random vs dict model
    ram=RAM(6); model={}
    ok=True
    for _ in range(500):
        a=rng.randrange(64); v=rng.randrange(65536); ld=rng.random()<0.6
        ram.tick(v,ld,a)
        if ld: model[a]=v
        if ram.peek(a)!=model.get(a,0): ok=False
    ck("ram64 vs model 500",ok)
    #6 RAM512 spot addresses incl boundaries
    ram=RAM(9)
    for a in (0,1,255,256,511): ram.tick(a*3+1,1,a)
    ck("ram512 boundaries", all(ram.peek(a)==a*3+1 for a in (0,1,255,256,511)) and ram.peek(2)==0)
    #7 load=0 never writes anywhere (RAM16)
    ram=RAM(4)
    for a in range(16): ram.tick(0xFFFF,0,a)
    ck("ram load0 noop", all(ram.peek(a)==0 for a in range(16)))
    #8 PC inc sequence
    pc=PC()
    for _ in range(5): pc.tick(0,0,1,0)
    ck("pc inc5", pc.out==5)
    #9 PC priority reset>load>inc, hold
    pc.tick(100,1,1,0); ck("pc load beats inc", pc.out==100)
    pc.tick(200,1,1,1); ck("pc reset beats load", pc.out==0)
    pc.tick(7,0,0,0); ck("pc hold", pc.out==0)
    #10 PC wraparound 0xFFFF+1=0
    pc.tick(0xFFFF,1,0,0); pc.tick(0,0,1,0)
    ck("pc wrap", pc.out==0)
    #11 counter built from register+inc logic counts mod 65536 (spot)
    pc=PC(); pc.tick(65534,1,0,0)
    seq=[]
    for _ in range(4): pc.tick(0,0,1,0); seq.append(pc.out)
    ck("counter wrap seq", seq==[65535,0,1,2])
    #12 RAM16K address decode smoke (k=14 tree would be 16384 regs; use k=12=RAM4K full write sample)
    ram=RAM(12); addrs=[0,2048,4095]+[rng.randrange(4096) for _ in range(50)]
    for a in addrs: ram.tick((a*7)&0xFFFF,1,a)
    ck("ram4k decode", all(ram.peek(a)==(a*7)&0xFFFF for a in addrs))
    passed=sum(1 for _,c in checks if c)
    for name,c in checks: print(("PASS " if c else "FAIL ")+name)
    print(f"{passed}/{len(checks)}")
    assert passed==len(checks)

if __name__=="__main__": main()
