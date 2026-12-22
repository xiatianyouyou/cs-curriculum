# Day 17 Problems (Lecture 18: Taylor series / 泰勒级数)
1. e^x at 0: derivatives all 1, so e^x = 1 + x + x²/2! + x³/3! + …, radius ∞. 系数是 f⁽ᵏ⁾(0)/k!，阶乘压住任何幂。
2. sin x = x − x³/3! + x⁵/5! − … (odd only, alternating); cos x = 1 − x²/2! + x⁴/4! − … (even). 奇函数只剩奇次幂，偶函数只剩偶次幂。
3. 1/(1−x) = 1 + x + x² + … only for |x|<1; at x=2 partial sums explode. 收敛半径外级数不等于函数，再多项也没用。
4. ln(1+x) = x − x²/2 + x³/3 − …, −1<x≤1; x=1 gives ln2 but converges slowly (error ~1/n). 端点要单独查，交错级数误差不超过首个舍去项。
5. arctan x = x − x³/3 + x⁵/5 − …; x=1 gives π/4 (Leibniz), painfully slow. 积分 1/(1+x²) 的几何级数逐项得到。
6. Error control: more terms ⇒ smaller error inside radius (e^1: 5 terms err≈1.6e-3, 10 terms err≈3e-7). 近似先问在不在收敛半径内，再问要几项够精度；级数在半径内可逐项求导积分（sin′=cos 由级数直接看出）。
