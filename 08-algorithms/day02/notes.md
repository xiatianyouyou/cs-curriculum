# Day02 Randomized Quicksort, Heapsort, Linear Sorts / 随机化快排、堆排序、线性排序

## English
- Randomized quicksort: pivot choice, not input order, decides fate. Indicator variables: pair (i,j) is compared iff one of them is the first pivot chosen from {i..j}, probability 2/(j-i+1). Summing gives E[C]=2(n+1)H_n-4n exactly (n=3 -> 8/3); simulation n=200 sorted input mean 1571 vs E 1563, worst case 19900 no longer reachable by adversarial ordering.
- Heapsort: build-heap bottom-up is O(n), not O(n log n) — nodes at height h number at most n/2^(h+1) and cost O(h); the height sum is <= n (verified: 994 at n=1000, actual build comparisons 1864 <= 2n). Extraction is n times O(log n). In-place, worst-case n log n guaranteed, but not stable and cache-unfriendly.
- Counting sort O(n+k) and radix LSD O(d(n+k)) beat the comparison lower bound by using key structure instead of comparisons; both are stable only with reversed placement traversal, and radix needs that stability every pass. 32-bit keys with base 256 = 4 passes.
- Bucket sort is linear only in expectation under uniformity (max bucket 5 at n=1000 uniform); skewed keys collapse it.

## 中文
- 随机化快排：命运由枢轴选择决定，不由输入顺序决定。指示变量法：数对 (i,j) 被比较当且仅当两者之一是 {i..j} 中最先被选中的枢轴，概率 2/(j-i+1)。求和得 E[C]=2(n+1)H_n-4n 精确式（n=3 为 8/3）；模拟 n=200 已排序输入均值 1571 对期望 1563，最坏 19900 不再能被敌意排序逼出。
- 堆排序：自底向上建堆是 O(n) 不是 O(n log n)——高度 h 的节点至多 n/2^(h+1) 个、每个代价 O(h)，高度求和 <= n（验证：n=1000 界 994，实际建堆比较 1864 <= 2n）。逐个取出是 n 次 O(log n)。原地、最坏 n log n 有保证，但不稳定且缓存不友好。
- 计数排序 O(n+k)、基数排序 LSD O(d(n+k)) 靠用键的结构而非比较，突破比较下界；两者都只有逆序放置遍历才稳定，基数排序每一趟都依赖这个稳定性。32 位键用基数 256 是 4 趟。
- 桶排序只在均匀分布期望下线性（n=1000 均匀时最大桶 5）；键一偏斜就崩。
