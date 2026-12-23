# Day08 Problems / 习题
- lp_np.py 12/12: classic LP 36 at (2,6); strong duality 60 random LPs exact fractions; weak duality; complementary slackness; infeasible detected; |VC|+|IS|=n 80 graphs; clique via complement; 3SAT->VC iff 60 formulas; unsat 8-clause case; subset-sum DP vs brute 80; triangle integrality gap 1.5 vs 2; Konig path VC=2.
- 卡点：朴素枚举顶点覆盖在21点图上爆炸，改成对未覆盖边分支（必取一端）加记忆化才跑得动——这本身就是NP难的体感。
