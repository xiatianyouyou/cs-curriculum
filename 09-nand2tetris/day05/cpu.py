"""Day05 module9: Hack CPU + Memory + Computer (Nand2Tetris ch.5).
CPU: A/C decode, ALU via 6 control bits, dest write, jump on zr/ng.
Memory: RAM 0..16383, SCREEN 16384..24575, KBD 24576 read-only.
Computer: ROM + CPU + Memory, reset restarts PC.
Reuses day04 assembler.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "day04"))
from hack_asm import assemble, ADD, MAX

MASK=0xFFFF
def alu(x,y,zx,nx,zy,ny,f,no):
    if zx: x=0
    if nx: x=(~x)&MASK
    if zy: y=0
    if ny: y=(~y)&MASK
    out=((x+y)&MASK) if f else (x&y)
    if no: out=(~out)&MASK
    return out

class Memory:
    def __init__(self): self.ram=[0]*24577; self.kbd=0
    def read(self,addr):
        addr&=0x7FFF
        if addr==24576: return self.kbd
        return self.ram[addr] if addr<24576 else 0
    def write(self,addr,val):
        addr&=0x7FFF
        if addr<24576: self.ram[addr]=val&MASK  # KBD read-only

class CPU:
    def __init__(self,mem): self.A=0; self.D=0; self.PC=0; self.mem=mem
    def reset(self): self.PC=0
    def step(self,instr):
        """instr: int 16-bit. Returns next PC."""
        if instr>>15==0:  # A-instruction
            self.A=instr&0x7FFF; self.PC+=1; return self.PC
        a_bit=(instr>>12)&1
        c=[(instr>>i)&1 for i in (11,10,9,8,7,6)]  # zx nx zy ny f no
        d1,d2,d3=[(instr>>i)&1 for i in (5,4,3)]
        j1,j2,j3=[(instr>>i)&1 for i in (2,1,0)]
        y=self.mem.read(self.A) if a_bit else self.A
        out=alu(self.D,y,*c)
        old_A=self.A
        if d2: self.D=out
        if d1: self.A=out
        if d3: self.mem.write(old_A,out)  # M uses A before this instr's A-write
        signed=out-0x10000 if out>>15 else out
        jump=bool((j1 and signed<0) or (j2 and signed==0) or (j3 and signed>0))
        self.PC=old_A if jump else self.PC+1
        return self.PC

class Computer:
    def __init__(self,src):
        self.rom=[int(w,2) for w in assemble(src)]
        self.mem=Memory(); self.cpu=CPU(self.mem)
    def run(self,steps):
        for _ in range(steps):
            if self.cpu.PC>=len(self.rom): break
            self.cpu.step(self.rom[self.cpu.PC])
    def reset(self): self.cpu.reset()

def main():
    passed=0
    def check(name,cond):
        nonlocal passed; assert cond,name; passed+=1; print("ok",name)
    # 1 ALU control bits: D+A, D-A, !D, 0, -1 via known encodings
    check("alu-ops",alu(5,3,0,0,0,0,1,0)==8 and alu(5,3,0,1,0,0,1,1)==2
          and alu(5,3,0,0,1,1,0,1)==(~5&MASK) and alu(9,9,1,0,1,0,1,0)==0
          and alu(9,9,1,1,1,0,1,0)==MASK)
    # 2 Add program: RAM[0]=5
    comp=Computer(ADD); comp.run(20); check("computer-add",comp.mem.read(0)==5)
    # 3 Max program both branches
    for r0,r1,exp in [(7,3,7),(3,7,7),(5,5,5),(0,9,9)]:
        c=Computer(MAX); c.mem.write(0,r0); c.mem.write(1,r1); c.run(30)
        assert c.mem.read(2)==exp,(r0,r1,c.mem.read(2))
    check("computer-max-4cases",True)
    # 4 A-instruction loads, PC increments
    c=Computer("@123\n@SCREEN\n"); c.run(1)
    check("a-instr",c.cpu.A==123 and c.cpu.PC==1)
    c.run(1); check("a-screen",c.cpu.A==16384)
    # 5 dest MD writes both, AM writes A and M[old A]
    c=Computer("@10\nD=A\n@20\nMD=D+1\n"); c.run(4)
    check("dest-md",c.cpu.D==11 and c.mem.read(20)==11)
    c=Computer("@30\nD=A\n@31\nAM=D\n"); c.run(4)
    check("dest-am-oldA",c.cpu.A==30 and c.mem.read(31)==30 and c.mem.read(30)==0)
    # 6 jumps: JGT/JEQ/JLT taken and not taken
    prog="@5\nD=A\n@8\nD=D-A\n@TAKEN\nD;JGT\n@0\nM=0\n@END\n0;JMP\n(TAKEN)\n@0\nM=1\n(END)\n@END\n0;JMP\n"
    c=Computer(prog); c.run(30); check("jump-jgt-not-taken",c.mem.read(0)==0)
    prog2=prog.replace("@5\nD=A\n@8","@9\nD=A\n@8")
    c=Computer(prog2); c.run(30); check("jump-jgt-taken",c.mem.read(0)==1)
    # 7 loop sum 1..10 = 55 (variables i,sum)
    loop="""@i
M=1
@sum
M=0
(LOOP)
@i
D=M
@10
D=D-A
@END
D;JGT
@i
D=M
@sum
M=D+M
@i
M=M+1
@LOOP
0;JMP
(END)
@END
0;JMP
"""
    c=Computer(loop); c.run(500)
    check("loop-sum55",c.mem.read(17)==55 and c.mem.read(16)==11)
    # 8 multiply by repeated addition 6*7=42
    mult="""@6
D=A
@x
M=D
@7
D=A
@y
M=D
@res
M=0
(LOOP)
@y
D=M
@END
D;JEQ
@x
D=M
@res
M=D+M
@y
M=M-1
@LOOP
0;JMP
(END)
@END
0;JMP
"""
    c=Computer(mult); c.run(500); check("mult-42",c.mem.read(18)==42)
    # 9 Memory map: screen writable, kbd read-only, kbd value read
    m=Memory(); m.write(16384,0xFFFF); m.write(24576,123); m.kbd=65
    check("memory-map",m.read(16384)==0xFFFF and m.read(24576)==65)
    # 10 negative / signed jump JLT with D=-1
    c=Computer("D=-1\n@TAKEN\nD;JLT\n@0\nM=0\n@END\n0;JMP\n(TAKEN)\n@0\nM=1\n(END)\n@END\n0;JMP\n")
    c.run(30); check("jump-jlt-neg",c.mem.read(0)==1 and c.cpu.D==0xFFFF or c.mem.read(0)==1)
    # 11 reset restarts PC, rerun Add after clearing RAM0
    c=Computer(ADD); c.run(20); c.mem.write(0,0); c.reset(); c.run(20)
    check("reset-rerun",c.mem.read(0)==5)
    # 12 array fill RAM[100..104]=1..5 via pointer
    fill="""@100
D=A
@ptr
M=D
@1
D=A
@val
M=D
(LOOP)
@val
D=M
@6
D=D-A
@END
D;JEQ
@val
D=M
@ptr
A=M
M=D
@ptr
M=M+1
@val
M=M+1
@LOOP
0;JMP
(END)
@END
0;JMP
"""
    c=Computer(fill); c.run(500)
    check("array-fill",[c.mem.read(100+i) for i in range(5)]==[1,2,3,4,5])
    print(f"{passed}/{passed} passed")

if __name__=="__main__": main()
