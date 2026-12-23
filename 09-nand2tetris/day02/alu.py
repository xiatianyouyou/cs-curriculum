"""Module 9 day02: Boolean arithmetic - half/full adder, Add16, Inc16, Hack ALU."""
import random
MASK=0xFFFF
def half_adder(a,b): return a^b, a&b          # sum, carry
def full_adder(a,b,c):
    s1,c1=half_adder(a,b); s,c2=half_adder(s1,c); return s, c1|c2
def add16(x,y):
    out=0; carry=0
    for i in range(16):
        s,carry=full_adder((x>>i)&1,(y>>i)&1,carry)
        out|=s<<i
    return out & MASK
def inc16(x): return add16(x,1)
def alu(x,y,zx,nx,zy,ny,f,no):
    """Hack ALU: returns (out, zr, ng)."""
    if zx: x=0
    if nx: x=(~x)&MASK
    if zy: y=0
    if ny: y=(~y)&MASK
    out=add16(x,y) if f else (x&y)
    if no: out=(~out)&MASK
    return out, int(out==0), int(bool(out&0x8000))
# canonical Hack functions: name -> (zx,nx,zy,ny,f,no)
FUNCS={
 '0':(1,0,1,0,1,0),'1':(1,1,1,1,1,1),'-1':(1,1,1,0,1,0),
 'x':(0,0,1,1,0,0),'y':(1,1,0,0,0,0),'!x':(0,0,1,1,0,1),'!y':(1,1,0,0,0,1),
 '-x':(0,0,1,1,1,1),'-y':(1,1,0,0,1,1),'x+1':(0,1,1,1,1,1),'y+1':(1,1,0,1,1,1),
 'x-1':(0,0,1,1,1,0),'y-1':(1,1,0,0,1,0),'x+y':(0,0,0,0,1,0),
 'x-y':(0,1,0,0,1,1),'y-x':(0,0,0,1,1,1),'x&y':(0,0,0,0,0,0),'x|y':(0,1,0,1,0,1),
}
def expect(name,x,y):
    return {'0':0,'1':1,'-1':MASK,'x':x,'y':y,'!x':(~x)&MASK,'!y':(~y)&MASK,
     '-x':(-x)&MASK,'-y':(-y)&MASK,'x+1':(x+1)&MASK,'y+1':(y+1)&MASK,
     'x-1':(x-1)&MASK,'y-1':(y-1)&MASK,'x+y':(x+y)&MASK,'x-y':(x-y)&MASK,
     'y-x':(y-x)&MASK,'x&y':x&y,'x|y':x|y}[name]

checks=[]
def ck(name,cond): checks.append((name,bool(cond))); print(("PASS" if cond else "FAIL"),name)
random.seed(54)

ck("half adder truth table", all(half_adder(a,b)==(a^b,a&b) for a in (0,1) for b in (0,1)))
ck("full adder truth table", all(full_adder(a,b,c)==((a+b+c)&1,int(a+b+c>=2)) for a in (0,1) for b in (0,1) for c in (0,1)))
ck("add16 random 500", all(add16(x:=random.randint(0,MASK),y:=random.randint(0,MASK))==(x+y)&MASK for _ in range(500)))
ck("add16 carry chain 0xFFFF+1=0 wrap", add16(0xFFFF,1)==0)
ck("inc16 random+wrap", all(inc16(x)==(x+1)&MASK for x in [0,1,0x7FFF,0xFFFF,12345]))
ck("two's complement -x = ~x+1", all(((-x)&MASK)==add16((~x)&MASK,1) for x in [0,1,5,0x8000,0xFFFF]))
ck("subtraction via complement 5-3=2, 3-5=-2", add16(5,(-3)&MASK)==2 and add16(3,(-5)&MASK)==(-2)&MASK)
# all 18 ALU functions on random inputs
ok=True
for name,bits in FUNCS.items():
    for _ in range(50):
        x,y=random.randint(0,MASK),random.randint(0,MASK)
        out,zr,ng=alu(x,y,*bits)
        if out!=expect(name,x,y) or zr!=int(out==0) or ng!=int(bool(out&0x8000)): ok=False
ck("ALU 18 functions x50 random (out/zr/ng)",ok)
ck("ALU zr: x-x=0 zr=1 ng=0", alu(123,123,*FUNCS['x-y'])==(0,1,0))
ck("ALU ng: 3-5 negative ng=1", alu(3,5,*FUNCS['x-y'])[1:]==(0,1))
ck("ALU overflow wrap 32767+1 = -32768 ng=1", alu(32767,1,*FUNCS['x+1'])==(0x8000,0,1))
# De Morgan route: x|y via ~(~x & ~y) is exactly the nx,ny,no trick
ck("OR via De Morgan in ALU bits", all(alu(x,y,*FUNCS['x|y'])[0]==(x|y) for x,y in [(0xF0F0,0x0FF0),(5,3),(0,0)]))
print(f"\n{sum(c for _,c in checks)}/{len(checks)} passed")
assert all(c for _,c in checks)
