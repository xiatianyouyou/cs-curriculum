# Day 4 (2026-12-20) — MIT 18.01 Lecture 4: chain rule & implicit differentiation
# 第4天：链式法则与隐函数求导

## Chain rule / 链式法则
If y = f(u), u = g(x), then dy/dx = f'(u)·g'(x). In Leibniz form the
"du" cancels — a mnemonic, not a proof (the proof needs care when Δu = 0).
复合函数的导数 = 外层导数 × 内层导数；莱布尼茨记号里 du "约掉"只是记法，
不是证明（Δu=0 时要小心）。

## Problem 1 — nested trig / 嵌套三角
y = sin(x²). Outer sin, inner x²: y' = cos(x²)·2x.
y = sin²x = (sin x)²: y' = 2 sin x·cos x = sin 2x.
Note sin(x²) ≠ sin²x — parentheses decide which is inner. 括号决定谁是内层。

## Problem 2 — chain + product / 链式加乘积
y = x·sin(3x). y' = sin(3x) + x·cos(3x)·3 = sin(3x) + 3x cos(3x).
At x = π/6: sin(π/2)=1, cos(π/2)=0, so y' = 1.

## Problem 3 — quotient inside a power / 幂套商
y = ((x+1)/(x−1))³. Let u = (x+1)/(x−1), u' = [(x−1)−(x+1)]/(x−1)² = −2/(x−1)².
y' = 3u²·u' = −6(x+1)²/(x−1)⁴.

## Problem 4 — implicit differentiation: circle / 隐函数：圆
x² + y² = 25. Differentiate both sides w.r.t. x, treating y as a function of x:
2x + 2y·y' = 0, so y' = −x/y (y ≠ 0).
At (3, 4): y' = −3/4. Tangent: y − 4 = −3/4 (x − 3). The radius to (3,4) has
slope 4/3; tangent slope −3/4 is its negative reciprocal — radius ⊥ tangent. ✓
对 x 求导、把 y 当 x 的函数；半径与切线垂直得到验证。

## Problem 5 — implicit: folium-type curve / 隐函数：叶形线型
x³ + y³ = 6xy. Differentiate: 3x² + 3y²y' = 6y + 6x y'.
Collect y': (3y² − 6x) y' = 6y − 3x², so y' = (2y − x²)/(y² − 2x).
At (3, 3) (check: 27+27=54=6·9 ✓): y' = (6−9)/(9−6) = −1. Tangent: y = −x + 6.

## Problem 6 — related rates preview / 相关变化率预演
A balloon's radius grows at dr/dt = 2 cm/s. V = (4/3)πr³, so
dV/dt = 4πr²·dr/dt (chain rule with t as the variable).
At r = 5: dV/dt = 4π·25·2 = 200π ≈ 628.3 cm³/s.
链式法则把"对 r 的变化率"换成"对 t 的变化率"。

## Verification / 验证
`chain_rule.py` checks Problems 1–3 and 6 against central differences, and
Problems 4–5 by numerically differentiating the explicit branch y(x) near the
point (circle: y=√(25−x²); folium: solve for y by bisection on the branch
through (3,3)) and comparing with the implicit formula.
