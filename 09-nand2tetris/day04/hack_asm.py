"""Day04: Hack machine language assembler (Nand2Tetris ch.4/6).
A-instruction: 0 + 15-bit value. C-instruction: 111 a c1..c6 d1d2d3 j1j2j3.
Two passes: labels first, then variables allocated from RAM[16].
"""
COMP = {  # mnemonic -> a + 6 control bits (zx nx zy ny f no), A-form; M-form flips a
    "0": "0101010", "1": "0111111", "-1": "0111010", "D": "0001100", "A": "0110000",
    "!D": "0001101", "!A": "0110001", "-D": "0001111", "-A": "0110011",
    "D+1": "0011111", "A+1": "0110111", "D-1": "0001110", "A-1": "0110010",
    "D+A": "0000010", "D-A": "0010011", "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
}
DEST = {"": "000", "M": "001", "D": "010", "MD": "011", "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011", "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4, "SCREEN": 16384, "KBD": 24576,
              **{f"R{i}": i for i in range(16)}}

def assemble(src):
    lines = []
    for raw in src.splitlines():
        line = raw.split("//")[0].strip().replace(" ", "")
        if line: lines.append(line)
    symbols = dict(PREDEFINED); pc = 0; prog = []
    for line in lines:  # pass 1: labels
        if line.startswith("("):
            assert line.endswith(")") and line[1:-1] not in symbols, line
            symbols[line[1:-1]] = pc
        else:
            prog.append(line); pc += 1
    out, next_var = [], 16
    for line in prog:  # pass 2: codegen
        if line.startswith("@"):
            sym = line[1:]
            if sym.isdigit():
                val = int(sym); assert 0 <= val <= 32767, line
            else:
                if sym not in symbols:
                    symbols[sym] = next_var; next_var += 1
                val = symbols[sym]
            out.append("0" + format(val, "015b"))
        else:
            dest, rest = line.split("=", 1) if "=" in line else ("", line)
            comp, jump = rest.split(";", 1) if ";" in rest else (rest, "")
            a_form = comp.replace("M", "A")
            assert a_form in COMP and dest in DEST and jump in JUMP, line
            bits = COMP[a_form]
            if "M" in comp: bits = "1" + bits[1:]
            out.append("111" + bits + DEST[dest] + JUMP[jump])
    return out

ADD = "@2\nD=A\n@3\nD=D+A\n@0\nM=D\n"
MAX = """@R0
D=M
@R1
D=D-M
@OUTPUT_FIRST
D;JGT
@R1
D=M
@OUTPUT_D
0;JMP
(OUTPUT_FIRST)
@R0
D=M
(OUTPUT_D)
@R2
M=D
(INFINITE_LOOP)
@INFINITE_LOOP
0;JMP
"""

if __name__ == "__main__":
    t = 0
    add = assemble(ADD)
    assert add == ["0000000000000010", "1110110000010000", "0000000000000011",
                   "1110000010010000", "0000000000000000", "1110001100001000"]; t += 1
    # D=A is 111 0 110000 010 000 ; M=D is 111 0 001100 001 000 (book values)
    assert assemble("D=A")[0] == "1110110000010000"; t += 1
    assert assemble("M=D")[0] == "1110001100001000"; t += 1
    # M-form flips only the a-bit: D=D+M vs D=D+A
    assert assemble("D=D+M")[0] == "1111000010010000"; t += 1
    # all 28 comp mnemonics (18 A-form + 10 M-form) assemble, distinct encodings
    comps = list(COMP) + [c.replace("A", "M") for c in COMP if "A" in c]
    assert len(comps) == 28 and len({assemble(f"D={c}")[0] for c in comps}) == 28; t += 1
    # dest/jump fields: AMD=D;JMP
    assert assemble("AMD=D;JMP")[0] == "1110001100111111"; t += 1
    # predefined symbols
    assert assemble("@SCREEN")[0] == "0" + format(16384, "015b")
    assert assemble("@KBD")[0] == "0" + format(24576, "015b")
    assert assemble("@R15")[0] == "0000000000001111"; t += 1
    # labels resolve to instruction index; forward reference works
    mx = assemble(MAX)
    assert len(mx) == 16 and mx[4] == "0000000000001010"   # @OUTPUT_FIRST -> 10
    assert mx[8] == "0000000000001100"                     # @OUTPUT_D -> 12
    assert mx[14] == "0000000000001110"; t += 1            # @INFINITE_LOOP -> 14
    # variables allocated 16,17,... in first-use order, reused after
    v = assemble("@i\nM=1\n@sum\nM=0\n@i\nD=M\n")
    assert v[0] == "0000000000010000" and v[2] == "0000000000010001" and v[4] == v[0]; t += 1
    # comments/blank lines/whitespace ignored; label-only lines emit nothing
    assert assemble("// hi\n\n  @2 // two\n(LOOP)\n D = A \n") == assemble("@2\nD=A\n"); t += 1
    # A-value bounds enforced
    for bad in ("@32768", "@-1"):
        try:
            assemble(bad); raise AssertionError(bad)
        except (AssertionError, ValueError):
            pass
    t += 1
    # duplicate label rejected
    try:
        assemble("(L)\n@1\n(L)\n@2\n"); raise AssertionError("dup label")
    except AssertionError as e:
        assert "dup" not in str(e)
    t += 1
    # every emitted word is 16 bits of 0/1
    assert all(len(w) == 16 and set(w) <= {"0", "1"} for w in mx + add); t += 1
    print(f"hack_asm {t}/{t} OK")
