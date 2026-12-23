# Day09 Approximation & Randomized / 近似与随机算法（模块8收尾）
- Approximation trades optimality for a proved ratio: maximal matching gives 2-approx vertex cover (|matching|<=OPT, take both ends); greedy set cover is H_n-approx; MST preorder is 2-approx metric TSP (MST<=OPT, shortcut by triangle inequality).
- 近似算法用可证的倍数换速度：极大匹配两端全取是顶点覆盖2近似；贪心集合覆盖是H_n近似；MST先序遍历是度量TSP的2近似，靠三角不等式抄近路。
- Randomized: expectation over coin flips, not inputs — randomized quicksort E[C]=2(n+1)H_n-4n on any input; Freivalds checks AB=C in O(n^2) with error <=2^-k; Karger contraction finds min cut with prob >=2/(n(n-1)), amplify by repetition; reservoir sampling keeps uniform k-sample of a stream.
- 随机算法的期望是对抛币求的：随机快排任何输入期望比较都一样；Freivalds用随机向量O(n^2)验矩阵乘法、错误率随轮数指数降；Karger随机收缩找最小割、重复放大成功率；蓄水池抽样流式均匀抽k个。
- Module 8 checkpoint: sorting/divide-conquer, hashing, trees, DP, greedy, graphs, shortest paths, MST, max-flow, LP duality, NP reductions, approximation, randomization — all with runnable evidence day01-day09.
- 模块8过关：排序分治、哈希、树、DP、贪心、图、最短路、MST、最大流、LP对偶、NP归约、近似、随机，day01-09全有可跑证据。
