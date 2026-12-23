# Module 6 Day 17 — NN training tricks / 神经网络训练技巧
- Standardization: a feature at scale 1000 next to one at scale 1 forces one shared lr to crawl for the small feature; z-scoring both dropped GD loss 3.2473 -> ~0.0000 in the same 300 steps. / 标准化：大尺度特征拖住共享学习率，z-score 后同 300 步损失 3.2473→约 0。
- Zero init never breaks symmetry: identical hidden rows get identical gradients forever (verified 50 steps still identical); random init differentiates immediately. / 全零初始化永不破对称，隐藏单元永远一模一样；随机初始化立刻分化。
- Init scale: W~N(0,1) summed over 200 inputs saturates tanh (87% |a|>0.99, gradient ~0); Xavier scale 1/sqrt(fan_in) keeps activations alive (0% saturated). / 初始化尺度：N(0,1) 让 tanh 87% 饱和梯度消失，Xavier 尺度 0% 饱和。
- Overfitting: degree-9 poly train MSE 0.0143 < degree-2 0.0217 but test MSE 0.0087 > 0.0017 — memorized noise. Ridge lam=0.1 pulls test to 0.0037; lam>=2 hurts again, strength must be tuned. / 过拟合：9 次多项式训练更低测试更高，背了噪声；岭回归 λ=0.1 拉回，λ 过大反伤，要调。
- Evidence: nn_training.py 10/10.
