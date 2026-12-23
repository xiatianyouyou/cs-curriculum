# Day21 Attention / 注意力机制

## English
- Scaled dot-product: softmax(QK^T/sqrt(d_k))V. Scaling because var(q.k)=d_k; unscaled softmax saturates and gradients vanish (measured var 4.1/74.1/456.9 at d=4/64/512, scaled ~1).
- Causal mask zeroes future weights; past outputs provably unchanged when future V changes. Output is a convex combination of V rows.
- Permutation-equivariant without positional encoding (verified by shuffling). Multi-head: d_model=512,h=8 -> d_k=64, QKVO params 4*d_model^2=1,048,576. Cost O(n^2) entries; path length between tokens = 1.
- Verified 15/15 in attention.py.

## 中文
- 缩放点积注意力：softmax(QK^T/√d_k)V。除以√d_k是因为var(q·k)=d_k，不缩放softmax饱和、梯度消失（实测d=4/64/512时方差4.1/74.1/456.9，缩放后≈1）。
- 因果掩码把未来权重清零；改未来V、过去输出不变已验证。输出是V行的凸组合。
- 无位置编码时置换等变（打乱验证）。多头：d_model=512、h=8则d_k=64，QKVO参数4·d_model²=1,048,576。代价O(n²)，任意两词路径长=1。
- 验证15/15。
