# Day22 Problems / 习题
1. Implement LayerNorm, sinusoidal PE, FFN, one encoder block in numpy; verify LN hand value, invariance, PE norm/similarity, FFN permutation equivariance, PE breaking it, param counts — done, `transformer.py` 16/16.
2. d_model=512 FFN params by hand: 512*2048+2048+2048*512+512=2,099,712 — matches code.
3. Pre-LN vs post-LN training stability — 挂账，模块16/18 深入时补。
