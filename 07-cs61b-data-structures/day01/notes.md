# Module 7 Day 1 — Dynamic arrays & amortized analysis / 动态数组与摊还分析
- Doubling growth: total copies 1+2+4+...<2n, so append is amortized O(1) though a single resize is O(n). / 倍增扩容总拷贝<2n，append 摊还 O(1)，单次扩容 O(n)。
- Accounting method: charge 3 per append (insert + copy self + save for a future copy). / 记账法每次收3。
- Shrink at quarter-full, not half: hysteresis prevents pop/append thrashing at the boundary. / 四分之一才缩容，防边界抖动。
- Array trade: O(1) index, O(n) insert/delete in middle. Circular buffer gives O(1) queue ends. / 数组索引快、中间插入慢；环形缓冲做队列。
- Evidence: dynamic_array.py 14/14 (1000 appends, cap 1024, copies 1023).
