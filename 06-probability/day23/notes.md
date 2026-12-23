# Day23 BERT vs GPT Pretraining / BERT与GPT预训练

## English
- BERT = encoder-only, bidirectional. MLM masks 15% of tokens (of those 80% [MASK], 10% random word, 10% unchanged — so fine-tuning, which has no [MASK], is not a total mismatch); loss only on masked positions. Plus NSP (IsNext 50/50). Strength: understanding (classification, QA extraction).
- GPT = decoder-only, causal mask (position i sees only <=i), next-token LM: every position is a training target (n-1 targets per n tokens), so signal per token is denser than MLM's 15%. Strength: generation.
- Perplexity = exp(avg NLL): uniform over 1000-word vocab -> PPL 1000; perfect -> 1. It is the LM yardstick.
- Size check: BERT-base (12 layers, d=768, vocab 30522) ~108.4M params by hand count (paper 110M with biases/LN/segment emb); GPT-2 small (vocab 50257) ~123.5M (paper 124M). Embedding table is a huge share at small d.

## 中文
- BERT=纯编码器、双向。MLM 遮 15% 的词（其中 80% 换 [MASK]、10% 换随机词、10% 不变——这样微调时没有 [MASK] 也不至于全对不上）；只在被遮位置算损失。加 NSP（IsNext 五五开）。强在理解（分类、抽取式问答）。
- GPT=纯解码器、因果掩码（位置 i 只看 ≤i）、下一词语言模型：每个位置都是训练目标（n 个词 n-1 个目标），每词信号比 MLM 的 15% 密。强在生成。
- 困惑度=exp(平均负对数似然)：1000 词表均匀分布 PPL=1000，完美预测=1。是语言模型的标尺。
- 规模核对：BERT-base（12层 d=768 词表30522）手算约108.4M（论文110M，差在偏置/LN/段嵌入）；GPT-2 small（词表50257）约123.5M（论文124M）。小 d 时嵌入表占比巨大。
