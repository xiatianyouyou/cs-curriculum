# Day22 Transformer Block / Transformer结构

## English
- Block = attention sublayer + position-wise FFN, each wrapped as LN(x + Sublayer(x)) (post-LN, original paper). Residual gives an identity gradient highway: a zero sublayer changes nothing, so deep stacks train.
- LayerNorm normalizes each token over its features (mean 0, var 1; LN[1,2,3]=[-1.225,0,1.225]), invariant to per-token scale/shift — unlike BatchNorm it does not depend on batch mates, so it works at any sequence length / inference batch 1.
- FFN is the same MLP per token (512->2048->512): permutation-equivariant by itself, and it holds ~2/3 of block params (2,099,712 of 3,152,384 at d=512; attention QKVO 1,050,624). Capacity mostly lives in FFN, mixing mostly in attention.
- Sinusoidal PE: bounded, distinct per position, norm sqrt(d/2)=16 at d=512, nearby positions more similar (sim 0.487 at distance1 vs 0.256 at 50), and adding PE breaks attention's permutation equivariance — that is how order enters.

## 中文
- 块=注意力子层+逐位置FFN，各包一层 LN(x+子层(x))（原论文 post-LN）。残差给梯度一条恒等高速路：子层为零时什么都不变，深堆才训得动。
- LayerNorm 对每个词的特征归一化（均值0方差1；LN[1,2,3]=[-1.225,0,1.225]），对单token缩放平移不变——不像 BatchNorm 依赖同批样本，任意序列长、推理 batch=1 都能用。
- FFN 是每个词共用同一 MLP（512→2048→512）：自身置换等变，且占块参数约2/3（d=512 时 2,099,712/3,152,384；注意力QKVO 1,050,624）。容量主要在FFN，混合主要在注意力。
- 正弦位置编码：有界、每位置不同、d=512 时范数 sqrt(d/2)=16、近位置更相似（距离1相似0.487 vs 距离50为0.256），加上它就打破注意力的置换等变——语序由此进入。
