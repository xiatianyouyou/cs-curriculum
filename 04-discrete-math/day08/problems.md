# Day 8 Problems — LLN/CLT + Module 4 checkpoint
1. Fair coin, n=10000: Var(sample mean)=? Chebyshev bound P(|mean-1/2|>=0.05)<=? (1/40000; <=1/100)
2. Sum of 30 dice: mean, var, sd; P(sum<=90) by CLT with continuity correction. (105, 87.5, ~9.35, ~0.061; sim 0.057)
3. Why does sd(mean) shrink like 1/sqrt(n), not 1/n? (Var divides by n, sd is its sqrt.)
Checkpoint mixed: induction sum, C(10,3), pigeonhole, Bayes base rate, binomial, handshaking, indicators, geometric E. All in lln_clt_checkpoint.py, 15/15.
