# Day 1: Boolean Logic / 布尔逻辑 (Nand2Tetris ch.1)
- NAND is functionally complete: NOT/AND/OR/XOR/Mux/DMux all built from NAND alone, truth tables verified. NAND一个门搭全部。
- OR via De Morgan: a OR b = NAND(NOT a, NOT b). 或门靠德摩根。
- Mux = selector: out = (a AND NOT sel) OR (b AND sel); DMux is its routing dual. 选择器与分发器互为对偶。
- Multi-bit = bitwise replication; Mux4/8Way = tree of Mux; DMux4/8Way = tree of DMux. 多位即逐位复制，多路即树形组合。
- Abstraction 接口先行: chip specified by interface+truth table, implementation hidden. 只看接口和真值表。
