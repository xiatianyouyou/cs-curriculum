# Day05 Problems / 习题
- cpu.py 15/15: ALU control bits; Computer runs Add (RAM0=5), Max 4 cases; dest MD/AM (M uses old A); JGT taken/not, JLT negative; loop sum1..10=55; multiply 6*7=42; memory map SCREEN/KBD read-only; reset rerun; array fill 100..104=1..5.
- 卡点：AM=D时M的地址是写A之前的旧A，跳转目标也是旧A；先存old_A再写寄存器。
