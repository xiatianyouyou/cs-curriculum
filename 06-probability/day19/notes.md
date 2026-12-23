# RNN 序列入门 / Recurrent Neural Networks
- h_t=tanh(Wxh x_t+Whh h_{t-1}+b)：隐藏状态是记忆，同一组权重每个时间步复用（CNN空间共享，RNN时间共享），参数量与序列长无关。
- 展开 unroll 后 BPTT 反向传播，梯度数值验一致（0.057122）。
- 梯度消失/爆炸：连乘 Whh，0.5^20≈1e-6 记不住远处，1.5^20>3000 爆炸；Whh=0.99 能记住30步前输入，0.5 不能。Vanishing/exploding gradients motivate LSTM/GRU.
- 顺序重要：[1,-1] 与 [-1,1] 终态不同。Order matters.
- 同步小尤情感计算：情绪随对话轮次演变，RNN 隐藏状态即情绪记忆。Emotion state over turns.
