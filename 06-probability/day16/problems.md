# Problems — Module 6 Day 16 / 习题
1. Prove no line separates XOR. / 证 XOR 不可线性分。— (0,1),(1,0) inside vs (0,0),(1,1) outside forces contradictory inequalities; brute force caps at 3/4.
2. Derive dL/dW1 for one hidden unit. / 推一隐藏单元的 dL/dW1。— dy * W2 * (1-h^2) * x, chain rule through tanh.
3. Why check gradients numerically? / 为什么数值验梯度？— catches sign/index errors analytic derivation hides; eps=1e-6 central difference.
4. Effect of lr too small / too large? / 学习率太小太大？— slow crawl vs oscillation/divergence (lr=50 fails here).
All verified in neural_net.py (10/10).
