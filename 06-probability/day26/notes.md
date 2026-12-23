# Day 26 Module 6 Checkpoint / 模块6收尾检查点
- Bayes: P(D|+)=0.0194 despite 99% sensitivity — base rate 0.1% dominates. 贝叶斯：基率压倒灵敏度。
- Linearity needs no independence: E[fixed points]=1 (sim 1.007); Var of sum does need covariance (cov 0.808, var_sum 3.634 = prediction). 期望线性免独立，方差和要协方差。
- CLT coverage 0.948 at n=100 exponentials; LLN sd shrinks 1/sqrt(n) (ratio 10.24 vs theory 10); CI width same law (ratio 2.00 for 4x n). 中心极限定理与1/√n律。
- MLE: mu=sample mean, sigma divides by n (2.089 < unbiased 2.091); Beta(2,2)+7H3T posterior mean 9/14. 极大似然与共轭先验。
- Markov/Chebyshev are loose insurance: actual tails 0.0067/0.0028 vs bounds 0.2/0.111. 马尔可夫/切比雪夫界很松。
- OLS recovers slope 2.996/intercept 2.031, R2=0.9965; degree-9 poly test MSE 0.0075 vs degree-1 0.0010 — variance overfit. 回归恢复真参数，高次多项式过拟合。
- Verdict: module 6 passed at B (can compute, simulate, and explain); next module 6 slot rolls into module 8/9 support. 模块6过关（B能用）。
