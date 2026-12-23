# Day02 Boolean Arithmetic / 布尔算术与ALU
- Half adder sum=XOR carry=AND; full adder = two half adders + OR carries; Add16 chains carries; Inc16=Add16(x,1). Two's complement: -x=~x+1, subtraction is addition.
- 半加器和异或进位与；全加器两个半加器拼；16位加法器串进位；补码 -x=~x+1，减法就是加法。
- Hack ALU: zx/nx zero/negate x, zy/ny same for y, f add-vs-and, no negate out; zr=(out==0), ng=sign bit. 18 functions from 6 control bits; OR via De Morgan ~(~x&~y).
- Hack ALU六控制位拼出18种函数；zr判零、ng判负；或运算靠德摩根。
