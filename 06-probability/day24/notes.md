# Day24 Fine-tuning, Transfer, LoRA / 微调、迁移、LoRA

## English
- Transfer ladder by trainable params: few-shot prompting (0, cost is context), linear probe (head only, 1538 params for BERT-base binary), LoRA (r=8 on Q,V: 294,912 = 0.272% of 108.4M), adapters (m=64: ~2.2%), full fine-tuning (100%, Adam state alone 1.73GB at 16 bytes/param).
- LoRA: freeze W, learn low-rank delta W=BA, rank r; merge back at inference so latency is unchanged. Works because task adaptation is intrinsically low-rank.
- Toy proof of feature transfer: 80 samples, probe on pretrained-style features [x1,x2,3x1x2] hits 0.945 on an XOR-like rule where raw linear gets 0.571 — representation, not data volume, is the gift of pretraining.
- Catastrophic forgetting: full FT on task B drove theta 1->-1, task A loss 4.0; small LR + few steps kept theta=0.809. Defenses: freeze, low LR, discriminative LR, replay, LoRA (base untouched).
- Negative transfer is real: always compare probe vs from-scratch baseline before trusting the pretrained features.

## 中文
- 按可训参数排的迁移阶梯：few-shot 提示（0，代价是上下文）、线性探针（只训头，BERT-base 二分类 1538 个）、LoRA（r=8 加 Q、V：294,912，占 108.4M 的 0.272%）、adapter（m=64 约 2.2%）、全量微调（100%，光 Adam 状态 16 字节/参数就是 1.73GB）。
- LoRA：冻住 W，只学低秩增量 ΔW=BA（秩 r）；推理时合并回去，延迟不变。能成立是因为任务适配本身近似低秩。
- 特征迁移的玩具证明：80 个样本，探针用预训练式特征 [x1,x2,3x1x2] 在 XOR 型规则上 0.945，原始线性只有 0.571——预训练送的是表示，不是数据量。
- 灾难性遗忘：全量微调任务 B 把 theta 从 1 推到 -1，任务 A 损失 4.0；小学习率少步数保住 theta=0.809。防法：冻结、低学习率、分层学习率、回放、LoRA（基座不动）。
- 负迁移真实存在：信预训练特征之前，先和从零基线比一比。
