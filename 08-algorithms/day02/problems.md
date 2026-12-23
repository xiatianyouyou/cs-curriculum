# Day02 Problems / 习题

1. Prove E[C]=2(n+1)H_n-4n with indicators. 用指示变量证期望比较次数公式。
   - Pair (i,j) compared w.p. 2/(j-i+1); sum verified exactly at n=10 against formula. 数对概率 2/(j-i+1)，n=10 求和与公式精确相等。
2. Why is build-heap O(n) but inserting n items O(n log n)? 为什么建堆 O(n)、逐个插入 O(n log n)？
   - Most nodes sit near leaves with tiny height; insertion pushes every item up from the bottom. 多数节点靠近叶子高度小；插入每件都从底部往上爬。
3. When does radix sort beat quicksort? 基数排序何时胜快排？
   - Fixed-width keys, d small, n large: 4 passes of n+256 for 32-bit. 定宽键、趟数少、n 大时。
4. Bucket sort failure mode? 桶排序失效方式？
   - Non-uniform keys pile into few buckets. 键不均匀全挤进少数桶。
