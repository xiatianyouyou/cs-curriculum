# 01-calculus — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念
- **Derivative as limit of secant slopes / 导数是割线斜率的极限**: f′(x0)=lim Δx→0 [f(x0+Δx)−f(x0)]/Δx. A tangent line is NOT merely "a line meeting the graph once" — it is the limit of secant lines PQ as Q→P. 切线不是"只交一点的线"，而是割线的极限位置。
- **Geometric = physical / 几何 = 物理**: slope of tangent = instantaneous rate of change (velocity is the example). 切线斜率就是瞬时变化率，速度是其一例。
- **Leibniz notation / 莱布尼茨记号**: Δy/Δx → dy/dx as Δx→0.
- **Power rule / 幂法则**: d/dx xⁿ = n·xⁿ⁻¹.
- **Average vs instantaneous / 平均 vs 瞬时**: average speed 80 ft/s vs impact velocity 160 ft/s for y=400−16t².

## What I built / 我做了什么
- 2026-12-18 Day 1: MIT 18.01 Lecture 1. Solved 5 problems in `day01/problems.md` (1/x derivative from definition, tangent intercepts 2x0/2y0, power rule, pumpkin, secant table) and verified every analytic answer numerically in `day01/derivatives_numeric.py` — all checks pass.
- 第 1 天：18.01 第 1 讲。`day01/problems.md` 做完 5 题，`day01/derivatives_numeric.py` 数值验证全部通过。

## Where I got stuck / 卡点与解决
- Numeric derivative with h=1e-16 returns 0.0, not 6: float64 cancellation, (3+h)² rounds to 9. Lesson: derivative is a limit; numerically pick h≈1e-7 balancing truncation vs roundoff. 数值求导 h 太小会被浮点抵消吞掉，h≈1e-7 是甜点区——这是今天最实际的卡点，已记录在习题 5。
- No paywall hit; OCW notes are free. 未遇付费墙。

## Checkpoint self-check / 过关自测
- [x] Derive f′ for 1/x from the definition / 能用定义推 1/x 的导数
- [x] Write tangent-line equation and intercepts / 能写切线方程与截距
- [x] Apply power rule; explain average vs instantaneous rate / 会用幂法则，能区分平均与瞬时变化率
- [ ] Rest of 18.01 (limits/differentiation rules/applications/integrals) + 18.02 — module checkpoint far away; next: Lecture 2 (limits & continuity). 其余 18.01/18.02 未学，离模块过关还远；下一步第 2 讲极限与连续。
