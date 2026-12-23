# Day04 Hack Machine Language / Hack机器语言
- A-instruction 0+15-bit value loads A (address or constant). C-instruction 111 a c1..c6 d1d2d3 j1j2j3: comp field is ALU control bits (zx nx zy ny f no), a-bit picks A vs M=RAM[A]; dest bits write A/D/M; jump bits test ALU out (<0, =0, >0).
- A指令把15位值装进A；C指令的comp段就是ALU控制位，a位选A还是M，dest位决定写回A/D/M，jump位按ALU输出符号决定跳不跳。
- Assembler two passes: pass1 labels = next instruction index; pass2 variables allocated from RAM[16] in first-use order; predefined SP/LCL/ARG/THIS/THAT/R0-R15/SCREEN/KBD.
- 汇编器两遍：第一遍记标签地址，第二遍变量从16起按首次出现分配；预定义符号固定地址。
