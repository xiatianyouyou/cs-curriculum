# Module 6 Day 16 — Neural network intro / 神经网络入门
- Perceptron = linear score + step; XOR is not linearly separable, best single line gets 3/4. / 感知机是线性加阶跃，XOR 不可线性分，单线最好 3/4。
- One hidden layer + nonlinearity (tanh) carves regions: two tanh ridges subtract into a bump, so XOR becomes learnable. / 一层隐藏加非线性就能切区域，两条 tanh 脊相减成凸包，XOR 可学。
- Backprop is just the chain rule layer by layer; verified against numeric gradients (<1e-5) for both W2 and W1-through-tanh. / 反向传播就是逐层链式法则，已用数值梯度验过两层。
- Training: full-batch GD lr=0.5, XOR MSE 0.6137 -> ~0 in 3000 epochs, preds exactly [0,1,1,0]; first step overshoots (loss spikes to 1.99) then settles; lr=50 never converges. / 全批梯度下降学会 XOR；第一步会冲过头，学习率过大不收敛。
- Emotion link: tiny MLP on (positive, negative) word counts classifies 6/6 toy sentiment sentences by sign. / 情感小例子：正负词计数喂小网络，6 句全对。
- Evidence: neural_net.py 10/10.
