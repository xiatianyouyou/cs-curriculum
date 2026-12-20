# Day 3 (2026-12-19) — MIT 18.01 Lecture 3: derivatives of sin/cos, product & quotient rules
# 第3天：三角函数导数、乘积法则与商法则

## Key facts used / 用到的已知极限
- lim_{h→0} sin h / h = 1
- lim_{h→0} (cos h − 1) / h = 0   (since (cos h−1)/h = −(sin h/h)·(sin h/(1+cos h)) → −1·0)

## Problem 1 — derive d/dx sin x and d/dx cos x from the definition / 用定义推导
sin(x+h) = sin x cos h + cos x sin h, so
[sin(x+h)−sin x]/h = sin x·(cos h−1)/h + cos x·(sin h/h) → sin x·0 + cos x·1 = cos x.
cos(x+h) = cos x cos h − sin x sin h, so
[cos(x+h)−cos x]/h = cos x·(cos h−1)/h − sin x·(sin h/h) → −sin x.
**d/dx sin x = cos x; d/dx cos x = −sin x.** (Radians are essential: the limit sin h/h=1 holds in radians only. 必须用弧度。)

## Problem 2 — product rule / 乘积法则
f(x)=x²·sin x. f′(x)=2x·sin x + x²·cos x. At x=π/2: f′=2·(π/2)·1+0=π.

## Problem 3 — quotient rule gives tan′ / 商法则求 tan 的导数
tan x = sin x/cos x. (tan x)′ = (cos x·cos x − sin x·(−sin x))/cos²x = 1/cos²x = sec²x.
Similarly (sec x)′ = sec x tan x (check numerically in code).

## Problem 4 — tangent line / 切线
y = x·cos x at x=π: y(π)=−π; y′=cos x − x sin x, y′(π)=−1−0=−1.
Tangent: y + π = −1·(x − π), i.e. y = −x. (Nice check: at x=π both give −π. 巧合验证。)

## Problem 5 — quotient with a removable point / 商函数
f(x)=sin x / x (x≠0). f′(x)=(x cos x − sin x)/x². f′(π/2)=(0−1)/(π²/4)=−4/π²≈−0.4053.
Note f itself extends continuously to f(0)=1 (Day 2 limit), but the quotient formula is not directly usable at 0.

## Problem 6 — small-angle approximation error / 小角近似误差
sin x ≈ x for small x because derivative at 0 is cos 0 = 1 (tangent line y=x).
At x=0.1: sin 0.1≈0.0998334, error≈1.67e−4 ≈ x³/6=1.67e−4. Error is cubic, not quadratic — because sin is odd. 误差是三次量级。

## Verification / 验证
`trig_derivatives.py` checks every derivative above against central differences
[f(x+h)−f(x−h)]/(2h), h=1e−6, tolerance 1e−6, plus the two key limits numerically.
