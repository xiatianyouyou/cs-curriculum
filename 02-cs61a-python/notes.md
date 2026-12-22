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

## Day 2 (2026-12-18 evening) — Composing Programs 1.4–1.5 designing functions & control / 函数设计与控制
- Design: one job per function, general names, docstring + doctest-style checks. 函数设计：一函数一职责、名字通用、写清规格。
- Control: if/elif/else, while, for; conditional expressions; short-circuit and/or return operand values, not just booleans. 控制流与短路求值返回操作数值本身。
- `day02/control.py`: absolute/fib/is_prime/sum_primes + short-circuit checks, all pass. Next: 1.6 higher-order functions.

## Day 3 (2026-12-19) — Composing Programs 1.6 higher-order functions / 高阶函数
- Functions as arguments (summation abstraction) and return values (make_adder/compose1/curry2, lexical scope); improve(update, close) powers Newton sqrt and cube_root; lambda + trace decorator. `day03/higher_order.py` **14/14 pass**. Next was 1.7 recursion.
- 函数作参数与返回值、词法作用域、通用迭代改进；14/14 全过。

## Day 4 (2026-12-20) — Composing Programs 1.7 recursive functions / 递归函数
### Key concepts / 核心概念
- **Base case + recursive step / 基例与递归步**: trust the recursive call on a simpler input (leap of faith). 相信更小输入的递归调用。
- **Tree recursion / 树递归** repeats subproblems: naive fib(15) = 1973 calls; memoization/iteration fixes it. 朴素 fib 重复计算，记忆化/迭代解决。
- **Mutual recursion / 互递归**: Luhn check splits plain/doubled digit sums into two functions calling each other. Luhn 校验用互递归拆分。
### What I built / 我做了什么
- `day04/recursion.py`: sum_digits, fact/fact_iter, fib naive vs memo vs iter (fib(50) via memo), Luhn validation (79927398713 valid), count_partitions(6,4)=9, cascade — **15/15 checks pass**.
- 递归全套练习 15/15 全过。
### Where I got stuck / 卡点
- Nothing blocked; the fib call count (1973 for n=15) is the concrete warning that correct recursion can still be exponentially wasteful. 递归写对不等于跑得动。
- No paywall; Composing Programs is free. 未遇付费墙。
### Checkpoint self-check / 过关自测
- [x] Write base+step recursion; explain tree vs linear / 能写基例+递归步，分清树/线性递归
- [x] Mutual recursion (Luhn) and count_partitions / 互递归与划分计数
- [ ] Rest of CS61A (next: 2.1–2.2 data abstraction / sequences) — module checkpoint still far. 下一步数据抽象；离模块过关还远。

## Day 5 (2026-12-21) — Composing Programs 2.1–2.2 data abstraction / 数据抽象
### Key concepts / 核心概念
- **Data abstraction / 数据抽象**: separate how data is used (constructors/selectors) from how it is represented; user code crosses only the abstraction barrier. 使用与表示分离，只经构造器/选择器。
- **Rational numbers / 有理数**: reduce by gcd and normalize sign in the constructor, so every value is canonical. 构造时约分、符号归分子。
- **Pairs from functions / 函数造 pair**: closure dispatch pair(x,y)(0/1) — data needs no built-in compound type, only functions + lexical scope (Day 3 pays off). 只用函数和词法作用域就能造数据。
- **Closure property / 闭包性质**: pairs of pairs nest, so compound data composes. pair 套 pair 可组合。
### What I built / 我做了什么
- `day05/data_abstraction.py`: functional pair, rational ADT (add/mul/div/equal/str, exact H4=25/12, zero-denominator guard), plus a barrier proof swapping the representation to a list with identical results — **15/15 checks pass**.
- 函数式 pair + 有理数 ADT + 换表示屏障证明，15/15 全过。
### Where I got stuck / 卡点
- Nothing blocked. Noted: exact rational H4=25/12 vs float drift is the concrete payoff of the ADT. 无卡点；精确有理数是 ADT 的实际收益。
- No paywall; Composing Programs is free. 未遇付费墙。
### Checkpoint self-check / 过关自测
- [x] Build an ADT behind constructors/selectors; swap representation safely / 能建 ADT 并安全换表示
- [x] Implement pair with closures only / 能只用闭包实现 pair
- [ ] Rest of CS61A (next: 2.3 sequences / 序列) — module checkpoint still far. 离模块过关还远。
