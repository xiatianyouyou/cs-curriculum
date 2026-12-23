# Day05 CPU, Memory, Computer / CPU与整机
- CPU decodes: A-instruction loads A; C-instruction feeds D and A-or-M into ALU (6 control bits), dest bits write A/D/M (M address = A before this instruction), jump bits test sign of ALU out and load PC from old A.
- CPU译码：A指令装A；C指令把D与A或M送ALU，dest位写回A/D/M（M地址用本条执行前的旧A），jump位看ALU输出符号、跳到旧A。
- Memory map: RAM 0-16383, SCREEN 16384-24575, KBD 24576 read-only. Computer = ROM (program) + CPU + Memory; reset only restarts PC. With assembler (day04) the full stack runs Add/Max/loops/multiply/array fill.
- 内存映射：RAM、屏幕、键盘只读。整机=ROM加CPU加内存，复位只重启PC。配上汇编器，整条链能跑加法、最大值、循环、乘法、填数组。
