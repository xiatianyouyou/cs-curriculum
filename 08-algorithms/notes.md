# 08-algorithms — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念

## What I built / 我做了什么

## Where I got stuck / 卡点与解决

## Checkpoint self-check / 过关自测

## Day02 随机化快排/堆排序/线性排序 Randomized quicksort, heapsort, linear sorts
随机枢轴使期望比较 2(n+1)H_n-4n 精确成立，敌意输入逼不出最坏；建堆 O(n) 靠高度求和；计数/基数靠键结构突破比较下界，稳定性来自逆序放置。Random pivots give E[C]=2(n+1)H_n-4n exactly; build-heap is O(n) by the height sum; counting/radix beat the comparison bound via key structure, stability from reversed placement. 14/14.
# Day08 LP Duality & NP / 线性规划对偶与NP归约
- Primal max c.x, Ax<=b, x>=0; dual min b.y, A^T y>=c, y>=0. Weak duality: feasible primal <= feasible dual; strong: optima equal. Optimum at a vertex (n tight constraints); complementary slackness pairs positive variables with tight constraints. Max-flow=min-cut is LP duality in disguise.
- 原问题求最大、对偶求最小，任一可行原值不超过任一可行对偶值，最优时相等；最优解在顶点（n个约束取紧）；互补松弛：变量为正对应约束取紧。最大流=最小割就是对偶的特例。
- NP: verify in poly time. VC/IS/clique inter-reduce (complement: |VC|+|IS|=n; clique in G = IS in complement). 3SAT->VC: variable edge + clause triangle, k=nvars+2*nclauses. LP relaxation of VC on triangle gives 1.5 vs integer 2 (integrality gap) — why NP-hardness bites. Subset-sum DP is pseudo-polynomial (target exponential in input bits).
- NP是能快速验证；顶点覆盖/独立集/团靠补图互化；3SAT归约到顶点覆盖：变量边加子句三角，k=变量数+2×子句数。三角形上LP松弛得1.5、整数最优2，间隙说明难在哪；子集和DP只是伪多项式。
# Day09 Approximation & Randomized / 近似与随机算法（模块8收尾）
- Approximation trades optimality for a proved ratio: maximal matching gives 2-approx vertex cover (|matching|<=OPT, take both ends); greedy set cover is H_n-approx; MST preorder is 2-approx metric TSP (MST<=OPT, shortcut by triangle inequality).
- 近似算法用可证的倍数换速度：极大匹配两端全取是顶点覆盖2近似；贪心集合覆盖是H_n近似；MST先序遍历是度量TSP的2近似，靠三角不等式抄近路。
- Randomized: expectation over coin flips, not inputs — randomized quicksort E[C]=2(n+1)H_n-4n on any input; Freivalds checks AB=C in O(n^2) with error <=2^-k; Karger contraction finds min cut with prob >=2/(n(n-1)), amplify by repetition; reservoir sampling keeps uniform k-sample of a stream.
- 随机算法的期望是对抛币求的：随机快排任何输入期望比较都一样；Freivalds用随机向量O(n^2)验矩阵乘法、错误率随轮数指数降；Karger随机收缩找最小割、重复放大成功率；蓄水池抽样流式均匀抽k个。
- Module 8 checkpoint: sorting/divide-conquer, hashing, trees, DP, greedy, graphs, shortest paths, MST, max-flow, LP duality, NP reductions, approximation, randomization — all with runnable evidence day01-day09.
- 模块8过关：排序分治、哈希、树、DP、贪心、图、最短路、MST、最大流、LP对偶、NP归约、近似、随机，day01-09全有可跑证据。
