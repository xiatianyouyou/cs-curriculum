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

## Day 6 (2026-12-22) — Composing Programs 2.3 sequences / 序列
### Key concepts / 核心概念
- **Sequences / 序列**: lists, tuples, ranges, strings share len/index/slice/membership/iteration — one interface, many types (sequence abstraction). 同一接口多种类型。
- **Sequence processing / 序列处理**: map/filter/reduce patterns; comprehensions are the compact form; perfect numbers 6, 28, 496 found by divisor sums.
- **Strings / 字符串**: elements are strings, `in` tests substrings — the one place the abstraction leaks. in 查的是子串，是抽象的例外。
- **Trees & linked lists / 树与链表**: recursive compound data from lists/pairs; closure property again (Day 5 pays off). 递归复合数据，闭包性质再现。
### What I built / 我做了什么
- `day06/sequences.py`: list/range/string ops, divisors+perfect numbers, count, map/filter/reduce, tree ADT (count_leaves/tree_sum/tree_map), linked list (extend_link shares tail, verified by `is`) — **25/25 checks pass**.
- 序列全套练习 25/25 全过（extend_link 共享尾部用 is 验证）。
### Where I got stuck / 卡点
- Nothing blocked. Noted range(10**9) is a lazy sequence — len/index work without materializing. 无卡点；range 是惰性序列。
- No paywall; Composing Programs is free. 未遇付费墙。
### Checkpoint self-check / 过关自测
- [x] Process sequences with map/filter/reduce and comprehensions / 会序列处理
- [x] Build tree and linked-list ADTs recursively / 能递归建树与链表 ADT
- [ ] Rest of CS61A (next: 2.4 mutable data / 可变数据) — module checkpoint still far. 离模块过关还远。

## Day 7 (2026-12-22) — CP 2.4 mutable data / 可变数据
- Aliasing: names bound to same object see each other's mutation; slice copy independent but shallow (inner lists shared). 别名共享，浅拷贝只拷一层。
- Identity `is` vs equality `==`; dict get-with-default counting. 同一性与相等性分开。
- `nonlocal` gives persistent local state (withdraw account); mutation breaks referential transparency. nonlocal 让局部状态活过多次调用。
- `day07/mutable_data.py` **12/12 pass**. Next: CP 2.5 object-oriented programming.

## Day 8 (2026-12-22) — CP 2.5 object-oriented programming / 面向对象
- Class = template, instance holds own attributes; class attributes shared until shadowed by instance assignment. 类属性共享，实例赋值即遮蔽。
- Inheritance + overriding (Checking.withdraw adds fee, reuses Account.withdraw); method = function bound to instance. 继承复用加改写。
- Message-passing dispatch (closure + dict-style) shows OOP is data abstraction + local state (Day 7 nonlocal pays off).
- `day08/oop.py` **11/11 pass**. Next: CP 2.6/2.7 implementing classes, generic functions.

## Day 9 (2026-12-22) — CP 2.6 implementing classes / 实现类与对象
- Built class/instance/method-binding/inheritance from dicts+closures: class=dict of attrs with base lookup, instance=dict, method=function bound to instance. 用字典加闭包从零实现 OOP，证明它不是魔法。
- Checking overrides withdraw (fee), inherits deposit/interest; class attr shared, instance assignment shadows. 类属性共享、实例赋值遮蔽。
- `day09/implementing_classes.py` **11/11 pass**. Next: CP 2.7 object abstraction / generic functions, then ch.3 interpreters.

## Day 10 (2026-12-22) — CP 2.7 object abstraction / 对象抽象
- Multiple representations behind one interface: complex numbers as rect (natural for +) and polar (natural for ×), type tags + dispatch in generic selectors. 多重表示加类型分发，调用方看不见内部表示。
- Generic add uses rect view, mul uses polar view; mixed-representation operands just work; same value in both reps gives identical results. 混合表示直接运算，同值不同表示结果一致。
- Adding a third representation only requires new selector branches — operations unchanged. 新增表示只改选择器，运算不动，这就是抽象屏障的价值。
- `day10/object_abstraction.py` **11/11 pass**. Next: CP ch.3 interpreters (3.1 intro / 3.2 functional programming).

## Day 11 (2026-12-22) — CP 3.1/3.2 interpreters & Scheme / 解释器与函数式编程
- Scheme: everything is an expression, prefix notation, special forms (quote/if/define/lambda/let/cond) don't evaluate all operands. 前缀表达式，特殊形式不全求值。
- Built a tiny evaluator: tokenize→parse→eval with chained environments; lambda captures its defining env (closure), recursion fact/fib work. 亲手写迷你解释器，环境链加闭包。
- Tail recursion idea noted for 3.3/3.4; lists via cons/car/cdr. 尾递归与 cons 链表。
- `day11/scheme_eval.py` **11/11 pass**. Next: CP 3.3 exceptions / 3.4 interpreters for languages with abstraction.

## Day 12 (2026-12-22) — CP 3.3/3.4 exceptions & interpreters with abstraction / 异常与带抽象的解释器
- Exceptions: raise/try/except/finally, custom classes, propagation; finally runs before except handles. 异常是把出错路径单独打包，finally 必跑。
- Lexical scope: lambda captures defining env (closure), not caller's — two counters independent. 词法作用域认出生地不认调用地。
- eval/apply mutual recursion; procedure = params+body+env as data; self-application gives recursion without define (fact(6)=720). eval/apply 互递归，自应用也能递归。
- `day12/exceptions_interpreter.py` **10/10 pass**. Next: CP 3.5 interpreters for languages with combination / tail recursion.

## Day 13 (2026-12-22) — CP 3.5 tail recursion / 尾递归
- Tail call: recursive call is the last action, accumulator carries state, frame can be reused; trampoline proves O(1) stack (sum 10000, even/odd 9999, fib 200). 尾调用加累加器，栈不长。
- let = lambda application, cond = nested if (derived forms). let/cond 是派生形式。
- `day13/tail_recursion.py` **11/11 pass**. Next: CP ch.4 data processing (4.1/4.2 implicit sequences / streams intro) or module checkpoint review.

## Day 14 (2026-12-22) — CP 4.1/4.2 implicit sequences / 隐式序列
- Lazy computation: range/map/filter/zip compute on demand; iterator = next + StopIteration, iter(it) is it, exhausted stays exhausted; iterable can mint fresh iterators. 惰性求值，迭代器一次性、可迭代对象可重复。
- Generators (yield) make infinite sequences usable via finite prefix (naturals, fibs); custom __iter__ gives the iterable interface. 生成器让无穷序列可取有限前缀。
- `day14/implicit_sequences.py` **13/13 pass** (incl. lexicon-sentiment baseline for affective-computing sync). Next: CP 4.2 streams / 4.3 declarative programming.

## Day 15 (2026-12-22) — CP 4.2 streams / 4.3 declarative / 流与声明式编程
- Stream = first + thunk for rest, rest memoized: infinite data (naturals, sieve primes) with finite work per prefix; map/filter lift to streams. 流是首元素加延迟的尾巴且只算一次，无穷数据按需取前缀，筛法求素数。
- Declarative: state what (select rows where status=checked) not step-by-step how; SQL/logic programming same idea. 声明式只说要什么不说怎么做。
- `day15/streams_declarative.py` **9/9 pass** (incl. lazy emotion-score stream for affective-computing sync). Next: CP 4.4/4.5 logic programming / unification.

## Day 16 (2026-12-22) — CP 4.4/4.5 logic programming / 逻辑编程与合一
- Declarative endpoint: facts + rules as data, query asks what; unification matches patterns with variables, backtracking search finds all bindings (renaming rule variables apart each use). 逻辑编程只给事实与规则，合一配变量、回溯找全部解，规则变量每次改名防串。
- Built mini engine: parent/grandparent/ancestor recursion + emotion-cue rule (smile+slow_speech→calm) for affective-computing sync. 亲手写迷你逻辑引擎，含情感线索规则同步小尤方向。
- `day16/logic_programming.py` **10/10 pass**. Next: CP ch.4 收尾 / 模块2过关复习，进模块3 C。

## Day 17 (2026-12-22) — CP 4.6/4.7 distributed & parallel / 分布式与并行
- Map-reduce: split into shards, map each independently, reduce partials; order irrelevant, empty shard harmless — parallelism is safe when workers share nothing. 分片独立算、最后合并，互不共享才安全并行。
- Shared mutable state races: two workers read-then-write lose an update; a lock serializes the critical section (8 threads × 1000 = exactly 8000). 共享可变状态必竞态，锁把临界区串行化。
- `day17/distributed_parallel.py` **9/9 pass** (incl. emotion-word map-reduce for affective-computing sync). Next: CP 4.8 / 模块2过关复习，进模块3 C。

## Day 18 (2026-12-22) — CP 4.8 / 模块2过关复习
- Checkpoint across abstraction (rational selectors), HOF/closures, OOP dispatch, lazy streams, tree/tail recursion, declarative query, map-reduce, mini eval. 全模块抽查：抽象、闭包、OOP、惰性、递归、声明式、并行、解释器。
- HCI sync: emotion-cue query + sentiment map-reduce in checkpoint. 同步小尤情感计算线索查询与情感词计数。
- `day18/module2_checkpoint.py` **10/10 pass**. Module 2 checkpoint done. Next: 模块3 C (CS50) + 模块4离散并行。
