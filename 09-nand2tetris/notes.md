# 09-nand2tetris — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念

## What I built / 我做了什么

## Where I got stuck / 卡点与解决

## Checkpoint self-check / 过关自测
# Day04 Hack Machine Language / Hack机器语言
- A-instruction 0+15-bit value loads A (address or constant). C-instruction 111 a c1..c6 d1d2d3 j1j2j3: comp field is ALU control bits (zx nx zy ny f no), a-bit picks A vs M=RAM[A]; dest bits write A/D/M; jump bits test ALU out (<0, =0, >0).
- A指令把15位值装进A；C指令的comp段就是ALU控制位，a位选A还是M，dest位决定写回A/D/M，jump位按ALU输出符号决定跳不跳。
- Assembler two passes: pass1 labels = next instruction index; pass2 variables allocated from RAM[16] in first-use order; predefined SP/LCL/ARG/THIS/THAT/R0-R15/SCREEN/KBD.
- 汇编器两遍：第一遍记标签地址，第二遍变量从16起按首次出现分配；预定义符号固定地址。
# Day05 CPU, Memory, Computer / CPU与整机
- CPU decodes: A-instruction loads A; C-instruction feeds D and A-or-M into ALU (6 control bits), dest bits write A/D/M (M address = A before this instruction), jump bits test sign of ALU out and load PC from old A.
- CPU译码：A指令装A；C指令把D与A或M送ALU，dest位写回A/D/M（M地址用本条执行前的旧A），jump位看ALU输出符号、跳到旧A。
- Memory map: RAM 0-16383, SCREEN 16384-24575, KBD 24576 read-only. Computer = ROM (program) + CPU + Memory; reset only restarts PC. With assembler (day04) the full stack runs Add/Max/loops/multiply/array fill.
- 内存映射：RAM、屏幕、键盘只读。整机=ROM加CPU加内存，复位只重启PC。配上汇编器，整条链能跑加法、最大值、循环、乘法、填数组。
