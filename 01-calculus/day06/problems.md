# Day 6 (2026-12-22) — Hyperbolic functions & linear approximation / 双曲函数与线性近似
MIT 18.01 Lecture 7 (Fall 2006): hyperbolic functions, then approximation — the tangent line as a local model, and Newton's method preview.
MIT 18.01 第 7 讲：双曲函数，然后是近似——切线作为局部模型，并预告牛顿法。

## Problem 1 — Definitions / 定义
sinh x = (e^x − e^{−x})/2 (odd), cosh x = (e^x + e^{−x})/2 (even), tanh x = sinh x / cosh x.
sinh 是奇函数，cosh 是偶函数；cosh 0 = 1, sinh 0 = 0, cosh x ≥ 1.
The graph of cosh is the catenary — the shape of a hanging chain. cosh 的图像是悬链线。

## Problem 2 — The key identity / 核心恒等式
cosh²x − sinh²x = 1. Proof: expand with e^x, e^{−x}; cross terms cancel:
[(e^x+e^{−x})/2]² − [(e^x−e^{−x})/2]² = (4·e^x·e^{−x})/4 = 1.
Note the minus sign (vs cos²+sin²=1): (cosh t, sinh t) parametrizes the hyperbola x²−y²=1,
just as (cos t, sin t) parametrizes the circle. 符号与三角相反，对应双曲线。

## Problem 3 — Derivatives / 求导
(sinh x)' = (e^x + e^{−x})/2 = cosh x.
(cosh x)' = (e^x − e^{−x})/2 = sinh x. (No sign flip, unlike cos' = −sin. 与 cos 求导多负号不同。)
(tanh x)' = (cosh²x − sinh²x)/cosh²x = 1/cosh²x = sech²x, using Problem 2.
Chain examples: d/dx sinh(x²) = 2x cosh(x²); d/dx ln(cosh x) = tanh x (the u'/u pattern again).

## Problem 4 — Inverse hyperbolic / 反双曲函数
y = arsinh x ⇔ x = sinh y. Implicit differentiation: 1 = cosh y · y', and cosh y = √(1+sinh²y) = √(1+x²),
so (arsinh x)' = 1/√(x²+1). Explicit form: arsinh x = ln(x + √(x²+1)).
Similarly (artanh x)' = 1/(1−x²) for |x|<1 — compare (arctan x)' = 1/(1+x²), sign flip again.
反双曲导数与反三角只差符号，正是双曲线对圆的影子。

## Problem 5 — Linear approximation / 线性近似
Near x=a: f(x) ≈ f(a) + f'(a)(x−a). The tangent line is the best linear model; error is second-order
in (x−a) when f'' is bounded. 切线是最优线性模型，误差是二阶小量。
- √(4.01) ≈ 2 + (1/(2·2))·0.01 = 2.0025 (true 2.002498…, error ≈ 1.6e−6)
- sin 0.1 ≈ 0.1 (error ≈ 1.7e−4); e^{0.02} ≈ 1.02 (error ≈ 2e−4); ln 1.03 ≈ 0.03 (error ≈ 4.4e−4)
- (1+x)^r ≈ 1 + rx for small x: (1.001)^10 ≈ 1.01, 1/√0.99 ≈ 1.005.
Rule of thumb: the approximation is good when the *relative* step is small, and the error sign
follows concavity (tangent lies below a concave-up graph, so √(4.01) estimate overshoots? No —
√ is concave down, tangent above graph, estimate 2.0025 > true value. 凹向决定误差符号。)

## Problem 6 — Quadratic approximation & Newton preview / 二次近似与牛顿法预告
Adding the quadratic term: f(x) ≈ f(a) + f'(a)(x−a) + f''(a)/2·(x−a)².
sin x ≈ x − x³/6 gives sin 0.5 ≈ 0.47917 (true 0.47943); e^x ≈ 1+x+x²/2 gives e^{0.1} ≈ 1.105 (true 1.10517).
Newton's method solves f(x)=0 by replacing f with its tangent line at the current guess:
x_{n+1} = x_n − f(x_n)/f'(x_n). For √2 (f=x²−2, x0=1.5): 1.5 → 1.41667 → 1.41422 → 1.41421356,
error roughly squares each step (quadratic convergence). 牛顿法就是反复用切线代替曲线，误差每步平方。
This is the same improve/update Newton sqrt from Composing Programs 1.6 (Day 3) — calculus explains why it converges so fast.
这正是第 3 天 CP 1.6 的牛顿开方；微积分解释了它为什么收敛这么快。
