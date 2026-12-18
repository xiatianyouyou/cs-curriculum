# Day 01 problems — MIT 18.01 Lecture 1 (Derivatives, slope, velocity, rate of change)
# 第 1 天习题 — 导数、斜率、速度与变化率

Source / 来源: MIT OCW 18.01 Lecture 1 notes (free). Numeric checks in `derivatives_numeric.py`, all passing.
来源：MIT OCW 18.01 第 1 讲讲义（免费）。数值验证在 `derivatives_numeric.py`，全部通过。

## 1. Derivative of 1/x from the definition / 用定义求 1/x 的导数
f(x)=1/x. Difference quotient:
[1/(x0+Δx) − 1/x0] / Δx = [(x0 − (x0+Δx)) / (x0(x0+Δx))] / Δx = −1 / (x0(x0+Δx)).
As Δx→0: f′(x0) = −1/x0². The derivative is negative everywhere (x0≠0), matching the falling graph.
Δx→0 时 f′(x0)=−1/x0²，处处为负，与图像下降一致。

## 2. Tangent line to y=1/x / y=1/x 的切线
At (x0, y0=1/x0): y − 1/x0 = −(1/x0²)(x − x0).
x-intercept (y=0): x = 2x0. y-intercept (x=0): y = 2y0 — also by the x↔y symmetry of y=1/x.
x 截距 2x0，y 截距 2y0（也可由 x、y 对称性得到）。Checked at x0=2: intercepts 4 and 1. ✓

## 3. Power rule / 幂法则
d/dx xⁿ = n·xⁿ⁻¹ (stated in lecture; proof for general n comes later / 讲义先给出，一般证明在后面).
Example: d/dx (x² + 3x¹⁰) = 2x + 30x⁹. Verified numerically for n=2,3,10,−1. ✓
Note n=−1 gives −x⁻², agreeing with problem 1 — the definition and the rule are consistent.
n=−1 时得 −x⁻²，与第 1 题一致：定义与法则自洽。

## 4. Pumpkin / 南瓜下落（物理解释）
y = 400 − 16t² (ft, s). Ground: 400−16t²=0 → t=5 s. Average speed = 400/5 = 80 ft/s.
Instantaneous velocity y′=−32t; at impact t=5: −160 ft/s — exactly twice the average speed,
because velocity grows linearly from 0. 落地瞬时速度 −160 ft/s，恰为平均速度两倍（速度从 0 线性增长）。✓

## 5. Secant → tangent, and why h≠0 / 割线→切线，以及为什么 h 不能取 0
f(x)=x² at x0=3: secant slope = ((3+h)²−9)/h = 6+h → 6. Table in script output. ✓
Numerically h=1e-16 gives slope 0.0 (catastrophic cancellation: (3+h)² rounds to 9 in float64).
So the derivative must be a limit, not "plug in h=0" — and numerically there is a sweet spot
(h≈1e-7 here) between truncation error (h too big) and roundoff (h too small).
数值上 h=1e-16 时斜率变成 0（浮点抵消），所以导数必须是极限而非代入 h=0；
数值求导存在最佳 h（此处约 1e-7），太大致截断误差、太小致舍入误差。
