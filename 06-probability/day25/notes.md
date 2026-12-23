# Day 25 Scaling Laws / 规模定律
- Chinchilla L(N,D)=E+A/N^α+B/D^β (α≈0.34, β≈0.28): fixed compute C=6ND sweep gives compute-optimal D/N in tens (sweep 39.8 with these constants; paper rule ≈20 tokens/param). 算力固定时参数与数据要配平。
- Power law L∝N^-0.076 (Kaplan): doubling compute cuts excess loss ×0.81 — diminishing returns predictable. 收益递减但可预测。
- Emergence toy: per-token p smooth, exact-match p^10 sharp (0.0000→0.834) — metric nonlinearity can manufacture "emergence". 涌现部分是度量非线性。
- Data repetition decays (equal-interval gains shrink); serving cost 2N·T dominates training 6ND at large T, so overtraining a small model (Llama style) wins total cost. 推理量大时小模型多训更划算。
