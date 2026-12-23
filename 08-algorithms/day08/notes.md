# Day08 LP Duality & NP / 线性规划对偶与NP归约
- Primal max c.x, Ax<=b, x>=0; dual min b.y, A^T y>=c, y>=0. Weak duality: feasible primal <= feasible dual; strong: optima equal. Optimum at a vertex (n tight constraints); complementary slackness pairs positive variables with tight constraints. Max-flow=min-cut is LP duality in disguise.
- 原问题求最大、对偶求最小，任一可行原值不超过任一可行对偶值，最优时相等；最优解在顶点（n个约束取紧）；互补松弛：变量为正对应约束取紧。最大流=最小割就是对偶的特例。
- NP: verify in poly time. VC/IS/clique inter-reduce (complement: |VC|+|IS|=n; clique in G = IS in complement). 3SAT->VC: variable edge + clause triangle, k=nvars+2*nclauses. LP relaxation of VC on triangle gives 1.5 vs integer 2 (integrality gap) — why NP-hardness bites. Subset-sum DP is pseudo-polynomial (target exponential in input bits).
- NP是能快速验证；顶点覆盖/独立集/团靠补图互化；3SAT归约到顶点覆盖：变量边加子句三角，k=变量数+2×子句数。三角形上LP松弛得1.5、整数最优2，间隙说明难在哪；子集和DP只是伪多项式。
