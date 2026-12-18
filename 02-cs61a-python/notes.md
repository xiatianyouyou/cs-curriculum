# 02-cs61a-python — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念
- **Three mechanisms of a language / 语言的三种机制** (Composing Programs 1.2): primitive expressions, means of combination, means of abstraction. 原始表达式、组合手段、抽象手段。
- **Call expressions / 调用表达式**: operator + operands; evaluate operator and operands, then apply. 先求值运算符与操作数，再应用。
- **Names & environment / 名字与环境**: assignment binds a name to a value in a frame; rebinding a name does not change values already computed from it. 赋值是把名字绑定到值；重新绑定不改变已算出的旧值。
- **Pure vs non-pure functions / 纯函数 vs 非纯函数**: pure = arguments in, value out, no side effects (easier to compose and test); `print` is non-pure and returns `None`. 纯函数无副作用、易组合易测；print 非纯，返回 None。
- **Defining functions / 定义函数** (1.3): `def` binds a name to a user-defined function; the body runs at call time in a new local frame, not at definition time. 函数体在调用时于新的局部帧中执行，不在定义时。

## What I built / 我做了什么
- 2026-12-18 Day 1: Composing Programs 1.2–1.3. `day01/functions.py`: square/cube/sum_squares/area/area_between (abstraction: reuse area), temperature conversion both ways with round-trip test, distance, percent_difference with explicit zero-base guard, rebinding demo, pure-vs-print demo — 15 checks, all pass.
- 第 1 天：《Composing Programs》1.2–1.3。`day01/functions.py` 共 15 项检查全部通过，含抽象复用、往返测试、零除守卫、重绑定与纯/非纯对照。

## Where I got stuck / 卡点与解决
- Nothing blocked; the one design decision was percent_difference(0, x): raise ValueError explicitly rather than let ZeroDivisionError leak or silently return inf. 唯一设计决定：零基数显式抛 ValueError，不放任除零或返回 inf。
- No paywall; Composing Programs is free online. 未遇付费墙，教材免费在线。

## Checkpoint self-check / 过关自测
- [x] Explain primitive/combination/abstraction with examples / 能举例讲清三种机制
- [x] Trace name binding and rebinding / 能追踪绑定与重绑定
- [x] Define and compose pure functions; distinguish return vs print / 能定义并组合纯函数，分清 return 与 print
- [ ] Rest of CS61A (higher-order functions, recursion, data abstraction, OOP, interpreters, projects) — next: 1.4 designing functions + 1.5 control. 其余 CS61A 未学；下一步 1.4 函数设计 + 1.5 控制。
