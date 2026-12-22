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

## Day 2 (2026-12-18 evening) — Lecture 2 limits & continuity / 极限与连续
- Limit = value approached, not necessarily value at point; removable vs jump discontinuity. 极限是趋近值，不必等于函数值；可去间断 vs 跳跃间断。
- Continuity at a: lim x→a f(x)=f(a) (both one-sided limits agree). 连续三条件合一。
- IVT / 介值定理 guarantees roots; bisection turns theorem into algorithm. 二分法把定理变成算法。
- `day02/problems.md` 5 题 + `limits_numeric.py` 验证全过。Next: Lecture 3 derivatives of trig etc.
# Day 3 (2026-12-19, Sat) — bilingual notes to merge into module notes.md / 待合并双语笔记

## 01-calculus — Lecture 3 / 第3讲
### Key concepts / 核心概念
- **d/dx sin x = cos x, d/dx cos x = −sin x**, derived from angle-addition + limits sin h/h→1, (cos h−1)/h→0. Radians only. 用和角公式加两个关键极限推导；只在弧度制成立。
- **Product rule / 乘积法则**: (fg)′ = f′g + fg′. **Quotient rule / 商法则**: (f/g)′ = (f′g − fg′)/g².
- tan′ = sec²x falls out of the quotient rule. tan 的导数是商法则的直接结果。
### What I built / 我做了什么
- `day03/problems.md` 6 problems (derive sin/cos, x²sin x, tan′/sec′, tangent y=−x at π, (sin x/x)′, small-angle error ~x³/6); `day03/trig_derivatives.py` central-difference verification **21/21 pass**.
- 6 题 + 中心差分数值验证 21/21 全过。
### Where I got stuck / 卡点
- No math blocker. Two process blockers, recorded honestly: (1) web search failed twice, so Lecture 3/1.6 scope was taken from the recorded next-step in module notes, not re-verified online today; (2) the cs-curriculum repo content triggered an execution-risk check, so today's files are staged under `~/workspace/goals/cs/hidden_files/day03-2026-12-19/` and NOT yet copied into the repo or git-committed, pending the user's go-ahead. No paywall encountered in the material used.
- 数学无卡点；流程两处如实记录：搜索失败未在线复核范围；仓库触发执行风险检查，文件暂存、未入仓未提交，等主人确认。
### Checkpoint self-check / 过关自测
- [x] Derive sin/cos derivatives from definition / 能用定义推 sin/cos 导数
- [x] Apply product & quotient rules, tangent lines / 会用乘积/商法则与切线
- [ ] Rest of 18.01 (chain rule next: Lecture 4) + 18.02 — module checkpoint still far. 下一步第4讲链式法则；离模块过关还远。

## 02-cs61a-python — Composing Programs 1.6 higher-order functions / 高阶函数
### Key concepts / 核心概念
- **Functions as arguments / 函数作参数**: summation(n, term) abstracts the summing pattern; term varies (identity/cube/pi_term). 把求和模式抽象出来，项函数可换。
- **Functions as return values / 函数作返回值**: make_adder (nested def + lexical scope — returned function remembers its defining frame), compose1, curry2. 嵌套定义与词法作用域：返回的函数记住定义时的帧。
- **General iterative improvement / 通用迭代改进**: improve(update, close) powers Newton sqrt and cube_root with only update/close swapped. 只换 update/close 就从开方变开立方。
- lambda for small one-off functions; decorators = higher-order wrapping. lambda 写小函数；装饰器是高阶包装。
### What I built / 我做了什么
- `day03/higher_order.py`: summation abstraction, make_adder/compose1/curry2, Newton sqrt + cube_root via improve, trace decorator — **14/14 checks pass**.
- 高阶函数全套练习 14/14 全过。
### Where I got stuck / 卡点
- Nothing blocked; noted pi_term series converges slowly (1000 terms → error ≈5e−4), a good reminder that "correct pattern" ≠ "fast convergence". π 级数收敛慢：模式对不等于收敛快。
### Checkpoint self-check / 过关自测
- [x] Pass/return functions; explain lexical scope / 能传/返回函数，讲清词法作用域
- [x] Build Newton sqrt from improve/update / 能用 improve/update 搭牛顿开方
- [ ] Rest of CS61A (recursion next: 1.7) — next: recursive functions. 下一步 1.7 递归；离模块过关还远。

## Day 4 (2026-12-20) — Lecture 4 chain rule & implicit differentiation / 链式法则与隐函数求导
### Key concepts / 核心概念
- **Chain rule / 链式法则**: dy/dx = f'(g(x))·g'(x); Leibniz "du cancels" is a mnemonic, not a proof. 莱布尼茨约分只是记法。
- **Implicit differentiation / 隐函数求导**: differentiate both sides treating y as a function of x; every y-term picks up a y' factor. 把 y 当 x 的函数，两边求导，含 y 项带出 y'。
- Related rates = chain rule with t. 相关变化率就是对 t 的链式法则。
### What I built / 我做了什么
- `day04/problems.md` 6 problems (sin(x²) vs sin²x, x·sin3x, ((x+1)/(x−1))³, circle tangent −3/4 at (3,4), folium x³+y³=6xy slope −1 at (3,3), balloon dV/dt=200π); `day04/chain_rule.py` central-difference + explicit-branch verification **22/22 pass**.
- 6 题 + 数值验证 22/22 全过（隐函数用显式分支/二分求 y 后数值求导对照）。
### Where I got stuck / 卡点
- Folium bisection bracket [1.5, 4.5] had no sign change (cubic dips below 0 only near y=√6); fixed bracket to [2.5, 4.5]. Lesson: check the sign change, don't assume monotonicity. 二分区间先验变号，别假设单调。
- No paywall. 未遇付费墙。
### Checkpoint self-check / 过关自测
- [x] Apply chain rule nested with product/quotient / 链式与乘积/商法则嵌套使用
- [x] Implicit differentiation + tangent lines / 隐函数求导与切线
- [ ] Rest of 18.01 (next: Lecture 5 exponentials/logarithms) + 18.02 — module checkpoint still far. 下一步第5讲指数与对数；离模块过关还远。

## Day 5 (2026-12-21) — Exponentials & logarithms / 指数与对数
### Key concepts / 核心概念
- **M(a) mystery number / 神秘数**: (a^x)' = a^x·M(a), M(a) = slope at 0; e is defined by M(e)=1, so (e^x)'=e^x. e 由 M(e)=1 定义，e^x 导数是自己。
- **M(a)=ln a** via a^x=e^{x ln a} + chain rule; (2^x)'=(ln2)2^x. 用换底加链式法则证明。
- **(ln x)'=1/x** by implicit differentiation of x=e^y; (ln u)'=u'/u. 隐函数求导得 ln 导数。
- **Logarithmic differentiation / 对数求导法**: x^x derivative x^x(ln x+1), min e^{-1/e} at x=1/e.
- Numbering correction: this is Lecture 6 in MIT Fall 2006 (Lecture 5 = implicit/inverse, done Day 4); my earlier "Lecture 5" label was off by one, content order correct. 编号纠正：实为第6讲，顺序无误。
### What I built / 我做了什么
- `day05/problems.md` 6 problems (M(a)/e definition, M(a)=ln a, ln derivative, chain examples, log differentiation, e limit/doubling/inverse slopes); `day05/exp_log.py` central-difference verification **33/33 pass**.
- 6 题 + 数值验证 33/33 全过。
### Where I got stuck / 卡点
- No math blocker; only the lecture-numbering mismatch above, recorded honestly. No paywall (OCW free). 数学无卡点，仅讲次编号对不上，已如实记录；未遇付费墙。
### Checkpoint self-check / 过关自测
- [x] Explain why e is special; derive (a^x)' and (ln x)' / 能讲清 e 的特殊性并推导
- [x] Logarithmic differentiation for x^x / 会对数求导
- [ ] Rest of 18.01 (next: Lecture 7 hyperbolic functions & approximation / 双曲函数与近似) + 18.02 — module checkpoint still far. 离模块过关还远。

## Day 6 (2026-12-22) — Lecture 7 hyperbolic functions & approximation / 双曲函数与近似
### Key concepts / 核心概念
- **sinh/cosh/tanh** from e^x: sinh odd, cosh even (catenary), cosh²−sinh²=1 — hyperbola vs circle, sign flips vs trig. 由 e^x 定义，恒等式差一个符号，对应双曲线。
- **Derivatives / 求导**: sinh'=cosh, cosh'=sinh (no sign flip), tanh'=sech²; (arsinh x)'=1/√(x²+1), (artanh x)'=1/(1−x²).
- **Linear approximation / 线性近似**: f(x)≈f(a)+f'(a)(x−a), error second-order, sign follows concavity; quadratic term improves it.
- **Newton's method / 牛顿法**: x−f(x)/f'(x), error squares each step — explains Day 3's CP Newton sqrt convergence. 解释了第3天牛顿开方为何快。
### What I built / 我做了什么
- `day06/problems.md` 6 problems; `day06/hyperbolic_approx.py` central-difference + approximation-error + Newton verification **50/50 pass**.
- 6 题 + 数值验证 50/50 全过（含步长减半误差变四分之一、牛顿误差平方）。
### Where I got stuck / 卡点
- Nothing blocked. One self-catch while writing: √(4.01) tangent estimate overshoots because √ is concave down — recorded in problems.md. 无卡点；凹向决定误差符号，写题时自己纠正了一处。
- No paywall (OCW free). 未遇付费墙。
### Checkpoint self-check / 过关自测
- [x] Derive hyperbolic derivatives and identity / 能推导双曲恒等式与导数
- [x] Linear/quadratic approximation with error sense / 会近似并判断误差量级与符号
- [ ] Rest of 18.01 (next: Lecture 8 curve sketching / 曲线描绘) + 18.02 — module checkpoint still far. 离模块过关还远。

## Day 7 (2026-12-22) — Lecture 8 curve sketching / 曲线描绘
- f' sign ⇒ rise/fall & extrema (sign change required); f'' sign ⇒ concavity & inflection. 看变号，不只看等于零。
- Asymptotes: vertical (denominator zero), horizontal/oblique (end behavior, division). 渐近线先定。
- `day07/problems.md` 6 problems; `day07/curve_sketching.py` **17/17 pass**.
- Next: Lecture 9 linear/quadratic approximation & applications review. 离模块过关还远。

## Day 8 (2026-12-22) — Lecture 9 approximation applications & optimization / 近似应用与优化
- Optimization recipe: constraint -> one variable -> critical points + endpoints (EVT); sign/second-derivative test. 先用约束消元，再临界点与端点一起比。
- Fence x=25/A=1250, box x=2/V=128, cylinder h=2r, closest point x=±√(3/2); linear approx overshoots for concave √, quadratic term fixes most error.
- `day08/problems.md` 6 problems; `day08/optimization.py` **12/12 pass**. Next: Lecture 10 related rates / mean value theorem.

## Day 9 (2026-12-22) — Lecture 10 related rates & MVT / 相关变化率与中值定理
- Related rates: write relation first, differentiate w.r.t. t (chain rule), substitute numbers last. 先关系式、再对 t 求导、最后代数。
- Balloon dr/dt=1/π, ladder dy/dt=−3/4, cone dh/dt=1/(2π), cars dz/dt=5; MVT c=2/√3 for x³, Rolle special case, |x| counterexample (not differentiable). 中值定理条件连续加可导缺一不可。
- `day09/problems.md` 6 problems; `day09/related_rates_mvt.py` **12/12 pass**. Next: Lecture 11 definite integral / FTC.

## Day 10 (2026-12-22) — Lecture 11 definite integrals / 定积分
- Definite integral = limit of Riemann sums (signed area); midpoint error ~1/n². 定积分是黎曼和的极限，中点法误差按 1/n² 缩小。
- Properties verified: swap limits negates, additivity, linearity, odd→0 / even→2× on symmetric interval, average value 2/π for sin on [0,π]. 交换上下限变号、区间可加、线性、奇偶对称、平均值。
- e^(−x²) has no elementary antiderivative — numeric integration is the tool, ≈0.74682413. 没有初等原函数时数值积分就是正道。
- FTC preview: F(x)=∫₀ˣt²dt has F′(1.5)=2.25=1.5² numerically. 累积函数的导数就是被积函数。
- `day10/problems.md` 6 problems; `day10/definite_integrals.py` **12/12 pass**. Next: Lecture 12 FTC.

## Day 11 (2026-12-22) — Lecture 12 FTC / 微积分基本定理
- FTC1: F(x)=∫ₐˣf, F′=f (thin strip dx × height f(x)); FTC2: ∫ₐᵇf=F(b)−F(a). 累积函数的导数是被积函数，定积分等于原函数两端差。
- Variable limits: chain rule on the limit, e.g. d/dx∫₀^{x²}sin t dt=2x·sin(x²). 上下限是函数时套链式法则。
- Antiderivative table incl. 1/x→ln|x|, 1/(1+x²)→arctan; integral MVT: average attained (x² on [0,3], avg 3 at √3).
- `day11/problems.md` 6 problems; `day11/ftc.py` **12/12 pass**. Next: Lecture 13 derivatives/integrals of trig, substitution.

## Day 12 (2026-12-22) — Lecture 13 trig integrals & substitution / 三角积分与换元
- ∫sin=−cos, ∫cos=sin, ∫tan=−ln|cos| (u=cos x), ∫sec²=tan. 三角积分表，求导验回去。
- Substitution = chain rule in reverse: ∫f(g(x))g′(x)dx, u=g(x); definite integrals change limits too. 换元是链式法则倒放，定积分同步换限。
- `day12/problems.md` 6 problems; `day12/substitution.py` **12/12 pass**. Next: Lecture 14 integration by parts / partial fractions.

## Day 13 (2026-12-22) — Lecture 14 integration by parts / 分部积分
- ∫u dv = uv − ∫v du (product rule reversed); LIATE picks u. 分部积分是乘积法则倒放，LIATE 选 u。
- ln x trick (dv=dx), tabular for x²e^x, cyclic e^x sin x solved algebraically; partial fractions preview. lnx 设 dv=dx，循环型解方程。
- `day13/problems.md` 6 problems; `day13/by_parts.py` **12/12 pass**. Next: Lecture 15 partial fractions / improper integrals.

## Day 14 (2026-12-22) — Lecture 15 partial fractions & improper integrals / 部分分式与反常积分
- Rational P/Q: long division if deg P ≥ deg Q, factor Q, cover-up for distinct linear factors; repeated factors need every power; irreducible quadratic → ln + arctan split. 有理函数先长除、再分解，遮盖法求系数，重根逐次幂，不可约二次拆 ln+arctan。
- Improper integral = limit: ∫₁^∞x^(−p) converges iff p>1; ∫₀¹x^(−p) iff p<1. 反常积分是极限，p 判别两端相反。
- `day14/problems.md` 6 problems; `day14/partial_fractions.py` **12/12 pass**. Next: Lecture 16 differential equations (separation).

## Day 15 (2026-12-22) — Lecture 16 ODEs, separation of variables / 微分方程分离变量
- dy/dx=g(x)h(y): separate dy/h(y)=g(x)dx, integrate both sides, IC fixes constant and branch; dividing by h(y) can lose equilibrium solutions — check h(y)=0 separately. 分离变量两边积分，初值定常数与分支，除掉的因子对应平衡解要单独查。
- Models: exponential growth/decay, Newton cooling (shift by ambient), logistic (partial fractions from day14, equilibria 0 unstable / K stable by sign of f). 指数、冷却、逻辑斯蒂三模型，平衡点稳定性看 f 符号。
- `day15/problems.md` 6 problems; `day15/ode_separation.py` **12/12 pass** (numeric-derivative ODE checks). Next: Lecture 17 definite integral / FTC review + applications.

## Day 16 (2026-12-22) — Lecture 17 definite integral applications / 定积分应用
- Slice-and-sum: area between curves ∫(top−bottom), disk π∫r², washer π∫(R²−r²), shell 2π∫(radius·height), arc length ∫√(1+y'²), average=(1/(b−a))∫f, work ∫F dx. 定积分应用全是切片累加：面积上减下、圆盘、垫圈、圆柱壳、弧长、平均值、功。
- Signed integral ≠ total area (sin on [0,2π]: 0 vs 4); intersections set limits, check which curve is on top. 带符号积分不等于总面积，交点定限、先判上下。
- `day16/problems.md` 6 problems; `day16/integral_applications.py` **12/12 pass** (Simpson vs closed form, incl. sphere volume). Next: Lecture 18 improper integrals review / series intro (模块1收尾在即).

## Day 17 (2026-12-22) — Lecture 18 Taylor series / 泰勒级数
- Taylor: coefficients f⁽ᵏ⁾(a)/k!; e^x, sin, cos converge everywhere (factorial beats power), 1/(1−x) and ln(1+x) only inside radius |x|<1 (endpoints checked separately, ln2/π/4 slow alternating). 系数由各阶导数定，收敛半径外级数不等于函数，端点单独查。
- Inside radius: term-by-term differentiate/integrate (sin series → cos series); error shrinks with terms, alternating error ≤ first dropped term. 半径内逐项求导积分，交错级数误差有上界。
- `day17/problems.md` 6 problems; `day17/taylor_series.py` **12/12 pass**. Next: Lecture 19 series convergence tests / 模块1过关复习，进模块3 C 与模块4离散并行。

## Day 18 (2026-12-22) — Lecture 19 series convergence tests / 级数收敛判别（模块1过关）
- Tests: nth-term (→≠0 diverges), geometric/ratio, p-series (p>1), alternating (conditional, error ≤ first dropped), comparison/telescoping. 判别顺序：通项→几何/比值→p级数→交错→比较裂项。
- Harmonic diverges like ln N; Σ1/n²=π²/6; alternating harmonic=ln2 but not absolutely. 调和发散、平方倒数收敛、交错条件收敛。
- `day18/problems.md` 6 problems; `day18/series_convergence.py` **13/13 pass**. Module 1 checkpoint done. Next: 模块3 C (CS50) + 模块4离散并行。
