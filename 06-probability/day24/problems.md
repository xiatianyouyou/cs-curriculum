# Day24 Problems / 习题

1. LoRA r=16 on Q,V,K,O for BERT-base: trainable count? BERT-base LoRA r=16 加 Q、V、K、O 可训多少？
   - 12 layers * 4 matrices * 16 * 1536 = 1,179,648 (~1.09%). 12层×4矩阵×16×1536=1,179,648（约1.09%）。
2. Why merge LoRA at inference? 推理时为什么合并 LoRA？
   - W+BA is one matrix again: zero extra latency, unlike adapters which add serial layers. 合并后仍是一个矩阵，零额外延迟；adapter 是串行加层。
3. Probe beats full FT when? 探针何时胜全量微调？
   - Tiny labeled data / domain close to pretraining: fewer params, less overfit and forgetting. 标注数据极少或领域接近预训练时：参数少、少过拟合少遗忘。
4. Sign of negative transfer? 负迁移的信号？
   - Probe below from-scratch baseline. 探针低于从零基线。
