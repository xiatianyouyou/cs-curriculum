# Module 7 Day 4 — Binary heap / priority queue / 二叉堆与优先队列
- A heap is a complete binary tree stored in an array (parent (i-1)//2, children 2i+1/2i+2) with heap order: parent <= children. It is NOT sorted — only the root is guaranteed minimal. / 堆是数组存的完全二叉树（父 (i-1)//2、子 2i+1/2i+2），只有堆序（父≤子），不是全序，只有根保证最小。
- push = append + sift up, pop = move last to root + sift down; both O(log n) = tree height. peek O(1). / 入堆尾部追加上浮、出堆末元素补根下沉，都是 O(log n) 树高；看堆顶 O(1)。
- heapify by sifting down from the last parent is O(n), cheaper than n pushes O(n log n): most nodes are near leaves and sift only a short way. / 从最后一个父节点下沉建堆是 O(n)，比逐个 push 的 O(n log n) 便宜：多数节点靠近叶子，下沉距离短。
- Priority queue entries (priority, counter, item): the counter breaks ties FIFO and stops Python comparing uncomparable items (dicts). / 优先队列存 (优先级, 计数器, 元素)：计数器同级先进先出，也避免比较不可比的元素（如 dict）。
- Top-k with a size-k min-heap: O(n log k) time, O(k) memory — beats sorting when k << n or data streams. Merge k sorted lists and streaming median (two heaps) are the same trick. / 大小 k 的小顶堆求 top-k：O(n log k)、O(k) 内存，k 远小于 n 或流式数据时胜过全排序；合并 k 个有序表、双堆流式中位数同理。
- Evidence: heap.py 14/14 (500 random pops sorted, heapify invariant, duplicates, empty-pop error, heapsort, top-10, PQ FIFO tie-break with dict items, matches heapq, merge 8 lists, two-heap lower median [5,1,5,3,5,3]).
