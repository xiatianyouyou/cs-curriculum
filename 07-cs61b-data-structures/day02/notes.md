# Module 7 Day 2 — Linked lists & iterators / 链表与迭代器
- Sentinel node: one dummy node whose next/prev wrap the list, so add/remove at ends need no empty-list special cases. / 哨兵节点环绕全表，头尾增删不用判空特例。
- Trade vs array: linked list add_first/add_last O(1), insert/delete given a node O(1), but get(i) O(n) — no random access, poor cache locality. / 链表头尾与已知节点增删 O(1)，但按下标取 O(n)，缓存不友好。
- Iterator protocol: __iter__/__next__ + StopIteration plugs into for/list()/sum()/comprehensions. / 迭代器协议让链表直接进 for、sum、推导式。
- Fail-fast: a mod-count snapshot in the iterator raises on mutation during iteration instead of silently skipping elements. / 迭代中改表用修改计数快照立刻报错，不静默跳元素。
- In-place reverse: swap next/prev on every node (sentinel included), O(n) time O(1) space. / 原地反转逐节点交换 next/prev，O(n) 时间 O(1) 空间。
- Evidence: linked_list.py 17/17 (order, get both ends, O(1) insert/remove by node, reverse twice, fail-fast, 100-item FIFO).
