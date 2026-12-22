# Module 4 Notes

## Day 2 (2026-12-22) Sets & predicates / 集合与谓词
EN: Set ops mirror logic connectives; |P(A)|=2^|A|; forall/exists over a finite domain are big AND/OR, negation swaps them.
中文：集合运算对应逻辑连接词；幂集大小 2^|A|；有限域上全称/存在量词就是大与/大或，否定互换。

## Day 3 (2026-12-22) Induction / 归纳证明
EN: Induction is base case plus step implication P(k)->P(k+1); verify the step identity F(k+1)-F(k), not spot values. Strong induction (3/5 stamps) needs enough bases to start the step. Euler n^2+n+41 prime pattern breaks at n=40: pattern is not proof.
中文：归纳 = 基础情形 + 归纳步 P(k)->P(k+1)，要验步的恒等式 F(k+1)-F(k)，不能只验几个数值。强归纳（3/5 邮票）基础情形要够多才能起步。欧拉多项式 n=40 就破，找规律不等于证明。
Evidence: day03/induction.py 12/12. Problems: day03/problems.md.

## Day 4 (2026-12-22) Counting & pigeonhole / 计数与鸽巢
EN: Permutations count order, combinations divide it out; Pascal identity and row sum 2^n tie counting to subsets. Pigeonhole: ceil(n/k) guarantees a box with that many; 6 numbers from 1..10 must contain a pair summing to 11.
中文：排列算顺序、组合把顺序除掉；帕斯卡恒等式和行和2^n把计数与子集连起来。鸽巢原理：ceil(n/k)保证某盒至少这么多；1..10取6个数必含一对和为11。
Evidence: day04/counting.py 12/12. Problems: day04/problems.md.

## Day 5 (2026-12-22) Graphs / 图论入门
- Handshaking sum deg=2|E|; BFS queue / DFS recursion; tree edges=n-1; bipartite iff no odd cycle (2-coloring). 握手定理、广搜队列深搜递归、树边数、二分图二染色。Evidence: day05/graphs.py 12/12.

## Day 6 (2026-12-22) Probability intro / 概率入门
- P = favourable/sample space; complement, conditional (shrink the space), union subtracts overlap, independence multiplies. 概率=有利/样本空间；补集、条件概率缩小空间、并集减重叠、独立才相乘。
- E, Var=E[X^2]-E[X]^2, linearity; Bayes posterior crushed by low base rate (1%->1/6); birthday threshold 23. 期望方差、线性性；贝叶斯被低基础率压住；生日阈值23人。Evidence: day06/probability.py 12/12.

## Day 7 (2026-12-22) Random variables / 随机变量入门
- PMF/CDF, E and Var from the distribution; Bernoulli E=p Var=p(1-p); Binomial E=np Var=np(1-p); Geometric E=1/p; Poisson E=Var=lambda. 分布列/累积、期望方差；三种经典分布的均值方差。
- Indicator linearity needs no independence (fixed points E=1); variances add only under independence (two dice Var=35/6). Markov/Chebyshev: universal but loose bounds. 指示变量线性性不要独立；方差相加要独立；马尔可夫/切比雪夫界通用但松。
- Evidence: day07/random_vars.py exact Fraction, 17/17. Problems: day07/problems.md.

## Day 8 (2026-12-22) LLN/CLT + checkpoint / 大数定律·中心极限定理·模块4收尾
- Sample mean -> mu (LLN); Var(mean)=sigma^2/n so sd shrinks 1/sqrt(n). 样本均值趋向期望，标准差按1/√n缩小。
- Standardized sum -> normal (CLT) whatever the shape; 30 dice P(sum<=90)~0.061 vs sim 0.057. 标准化后的和趋向正态，与原分布形状无关。
- Checkpoint mixed review passed. Evidence: day08/lln_clt_checkpoint.py 15/15 (seed 42). Module 4 done.
