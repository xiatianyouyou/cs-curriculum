# Day 1 Problems / 习题
1. Why is NAND complete but AND not? 为何NAND完备而AND不？
   NAND can make NOT (tie inputs); AND/OR alone are monotone, cannot invert. NAND能造非，单调门不能取反。
2. XOR from NAND count? XOR几个NAND？
   4 NANDs classic; my AND(OR,NAND) version uses more but verified by truth table. 经典4个。
3. Mux8Way16 sel bit order? 选择位顺序？
   sel[2] picks half, sel[1:0] picks within; must match DMux8Way convention. 高位选半，低位选内。
