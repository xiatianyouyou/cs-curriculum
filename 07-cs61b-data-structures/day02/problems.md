# Problems — Module 7 Day 2 / 习题
1. Why does a sentinel remove the empty-list branch in add_last? / 为什么哨兵能去掉 add_last 的判空分支？— sentinel.prev is always a real node to link after (itself when empty). / sentinel.prev 永远是可挂接的节点（空表时是它自己）。
2. Array vs linked list for: get(i) in a loop / insert at head 10^6 times / delete a known node. / 对比取舍 — array / linked / linked.
3. What bug does fail-fast prevent? / fail-fast 防什么 bug？— mutation mid-iteration silently skipping or repeating elements. / 迭代中改表静默跳过或重复元素。
4. Reverse a singly linked list with three pointers prev/cur/next; state invariants. / 三指针反转单链表并写不变式。— prev is the reversed prefix head; cur..end untouched.
All verified in linked_list.py (17/17).
