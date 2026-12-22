# Day 5 (2026-12-21) — Exponentials & logarithms / 指数与对数
MIT 18.01: recorded as "Lecture 5" in my notes; in the Fall 2006 numbering this is Lecture 6 (Lecture 5 = implicit differentiation & inverse functions, done Day 4). Content order unchanged.
记录里写第5讲，MIT 2006 编号实为第6讲（第5讲隐函数昨天已学），顺序无误。

## Problem 1 — The mystery number M(a) / 神秘数 M(a)
d/dx a^x = lim_{h→0} (a^{x+h}−a^x)/h = a^x · lim_{h→0} (a^h−1)/h = a^x·M(a).
M(a) is the slope of a^x at x=0. Numerically M(2)≈0.693<1<M(3)≈1.099, so some base between 2 and 3 has M=1; that base is **e≈2.71828**, defined by M(e)=1.
Hence (e^x)' = e^x: the exponential is its own derivative.
M(a) 是 a^x 在 0 处的斜率；e 定义为使 M(e)=1 的底，于是 e^x 的导数是它自己。

## Problem 2 — Why M(a)=ln a / 为什么 M(a)=ln a
Write a = e^{ln a}, so a^x = e^{x ln a}. Chain rule: d/dx a^x = e^{x ln a}·ln a = a^x ln a. So M(a)=ln a. In particular (2^x)' = (ln 2)2^x, (10^x)' = (ln 10)10^x.
把 a 写成 e^{ln a}，链式法则直接给出 M(a)=ln a。

## Problem 3 — Derivative of ln x / ln x 的导数
y = ln x ⇔ x = e^y. Differentiate w.r.t. x (implicit, Day 4): 1 = e^y·y' = x·y', so **y' = 1/x**.
Similarly (log_a x)' = 1/(x ln a) since log_a x = ln x / ln a.
用隐函数求导：x=e^y 两边求导得 y'=1/x。

## Problem 4 — Derivatives with chain/product rules / 复合求导
- d/dx e^{sin x} = e^{sin x}·cos x
- d/dx 2^{x²} = 2^{x²}·(ln 2)·2x
- d/dx ln(x²+1) = 2x/(x²+1)
- d/dx x·e^x = e^x(x+1)
- d/dx ln|sin x| = cos x/sin x = cot x  (the u'/u pattern / u'/u 模式)

## Problem 5 — Logarithmic differentiation / 对数求导法
y = x^x (x>0): ln y = x ln x ⇒ y'/y = ln x + 1 ⇒ **y' = x^x(ln x + 1)**. Minimum at x=1/e, value e^{−1/e}≈0.6922.
y = (x²+1)^{sin x}: ln y = sin x·ln(x²+1) ⇒ y' = y·[cos x·ln(x²+1) + sin x·2x/(x²+1)].
变量同时在底数和指数时，取对数再求导。

## Problem 6 — e as a limit, growth, solving / e 的极限与增长
- e = lim_{n→∞} (1+1/n)^n (continuous compounding limit / 连续复利极限); numeric check in code.
- Solve e^{2x}=5 ⇒ x = (ln 5)/2 ≈ 0.8047.
- Doubling: e^{kt}=2 ⇒ t = ln 2/k. Half-life analogously ln 2/k. 倍增时间 ln2/k。
- Tangent to e^x at (0,1): y = 1+x. Tangent to ln x at (1,0): y = x−1. Inverse functions, reciprocal slopes at corresponding points (1 vs 1 here; at e^x point a slope e^a, ln at e^a slope e^{−a}). 反函数对应点斜率互为倒数。

All analytic answers verified numerically in `exp_log.py` (central differences).
