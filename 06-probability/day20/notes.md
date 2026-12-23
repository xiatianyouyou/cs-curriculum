# Module 6 Day 20 — LSTM & GRU Gating / LSTM与GRU门控

## English
- RNN gradient multiplies Whh every step -> vanishes/explodes (day19). LSTM adds a cell state updated by addition: c_t = f_t*c_{t-1} + i_t*g_t, so dc_T/dc_0 = product of forget gates f_t. Learn f near 1 and the gradient highway stays open; f=0.99^50 ≈ 0.605 vs 0.5^20 ≈ 9.5e-7.
- Gates are sigmoid (0,1) valves: forget f (keep/erase old cell), input i (write candidate g=tanh), output o (expose tanh(c) as h). Forget-bias initialized to 1 so training starts by remembering.
- Verified by forcing gates: f~0 erases cell, f~1 keeps it, o~0 hides it; write once then 50 idle steps memory 0.9640 unchanged; numeric dc10/dc0 = sigmoid(1)^10 exactly.
- GRU merges cell+hidden, 2 gates: update z (h = (1-z)*candidate + z*h_prev), reset r (how much past enters candidate). Params 3 blocks vs LSTM 4: d_in=10,d_h=20 -> 1860 vs 2480, 25% fewer, often comparable quality.
- For emotion over long dialogue: forget gate decides which earlier mood still counts — learned, per-dimension, not a fixed decay.

## 中文
- RNN梯度每步连乘Whh导致消失/爆炸（第19天）。LSTM加一条加法更新的细胞状态：c_t=f_t*c_{t-1}+i_t*g_t，于是dc_T/dc_0=各步遗忘门连乘；学到f接近1梯度高速路就通，0.99^50≈0.605对0.5^20≈9.5e-7。
- 门是sigmoid(0,1)阀门：遗忘门f留/擦旧细胞，输入门i写候选g=tanh，输出门o把tanh(c)露成h。遗忘偏置初始化为1，训练一开始先记住。
- 强行拨门验证：f~0擦除、f~1保留、o~0藏住；写一次后空转50步记忆0.9640不变；数值梯度dc10/dc0与sigmoid(1)^10一致。
- GRU把细胞与隐藏合并，2个门：更新门z（h=(1-z)*候选+z*h_prev）、重置门r（过去进候选多少）。参数3块对LSTM4块：d_in=10,d_h=20时1860对2480，少25%，效果常相近。
- 长对话情绪：遗忘门决定早期心情还算多少——逐维学出来的，不是固定衰减。
