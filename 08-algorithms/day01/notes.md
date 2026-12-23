# Day01 Sorting & Divide and Conquer / 排序与分治

## English
- Merge sort: T(n)=2T(n/2)+Theta(n) -> Theta(n log n) always, stable (take left on ties), Theta(n) extra space; worst comparisons n=8 is 17 (exhaustively verified), under the comparison lower bound ceil(log2 n!) (n=10 -> 22) only asymptotically, never below it.
- Quicksort: in-place, average n log n, but first-element pivot on sorted input degenerates to n(n-1)/2=4950 comparisons at n=100; mid/random pivot avoids the common bad case. Not stable.
- Insertion sort is adaptive: n-1=99 comparisons on sorted n=100, n(n-1)/2 on reversed — best for small/nearly-sorted, which is why real hybrids (Timsort/introsort) switch to it for tiny runs.
- Inversion counting rides on merge: when a right element wins, all remaining left elements form inversions with it — O(n log n) instead of O(n^2) ([2,4,1,3,5]=3, reversed100=4950).
- Master theorem T(n)=aT(n/b)+Theta(n^d): compare d with log_b(a); merge sort and binary search are case 2 (extra log factor), 3T(n/2)+n is case 1 (~n^1.585, Karatsuba shape), 2T(n/2)+n^2 is case 3.

## 中文
- 归并排序：T(n)=2T(n/2)+Θ(n)，恒 Θ(n log n)，相等时取左边故稳定，需 Θ(n) 额外空间；n=8 最坏比较 17 次（全排列穷举验证），比较下界 ceil(log2 n!)（n=10 为 22）只能逼近不能突破。
- 快排：原地、平均 n log n，但首元素作枢轴遇已排序退化为 n(n-1)/2（n=100 时 4950 次）；取中/随机枢轴避开常见坏例。不稳定。
- 插入排序自适应：已排序 n=100 只比 99 次，逆序比 4950 次——小规模/近乎有序时最优，真实混合排序（Timsort/introsort）短段切换它正是此理。
- 逆序对计数搭归并的车：右边元素胜出时，左边剩余全部与它构成逆序——O(n log n) 代替 O(n²)（[2,4,1,3,5]=3，逆序100=4950）。
- 主定理 T(n)=aT(n/b)+Θ(n^d)：比 d 与 log_b(a)；归并与二分查找是情形2（多一个 log），3T(n/2)+n 是情形1（约 n^1.585，Karatsuba 形状），2T(n/2)+n² 是情形3。
