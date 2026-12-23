# Problems — Module 7 Day 4
1. Why is heapify O(n) not O(n log n)? (Nodes at height h number ~n/2^(h+1) and sift at most h; sum h/2^h converges, total O(n).)
2. Heap [1,3,2] — is it valid? Sorted? (Valid heap: 1<=3, 1<=2. Not sorted: 3 before 2. Heap order only constrains parent-child.)
3. Why top-k uses a MIN-heap for the k LARGEST? (Root is the smallest of the current top-k, i.e. the threshold a new element must beat; replace it in O(log k).)
4. Delete arbitrary element / decrease-key cost? (Need position index to find it O(1), then sift up or down O(log n); without index, search is O(n) — heap is bad at search.)
All verified in heap.py 14/14.
