# Day 7 Problems — Lecture 8 Curve Sketching 曲线描绘
1. f=x³−3x: f'=3x²−3, critical ±1; f' +→− at −1 ⇒ local max (−1,2); −→+ at 1 ⇒ local min (1,−2); f''=6x, inflection (0,0); odd function. 极大极小看 f' 变号，拐点看 f'' 变号。
2. g=x·e^(−x): g'=(1−x)e^(−x), max at x=1 value 1/e; g''=(x−2)e^(−x), inflection x=2; x→+∞ g→0 (horizontal asymptote), x→−∞ g→−∞.
3. h=(x²−1)/(x−2): vertical asymptote x=2 (sign flips), oblique asymptote y=x+2 (polynomial division, remainder 3/(x−2)→0), zeros ±1.
4. Why f'(c)=0 alone insufficient: x³ at 0, f'=0 but no extremum (no sign change). 只看等于零不够，必须看变号。
5. Concavity: f''>0 concave up (tangent below graph), f''<0 concave down (tangent above) — ties to Day 6 approximation error sign.
6. Sketching checklist: domain/asymptotes → intercepts → f' sign (rise/fall, extrema) → f'' sign (concavity, inflection) → end behavior. 顺序固定，不漏。
Verified by curve_sketching.py 17/17.
