# BST 二叉搜索树 / Binary Search Tree
- 不变量 invariant: 左<根<右，逐层收紧区间；中序遍历=排序。Inorder traversal yields sorted order.
- 查找/插入/删除 O(h)：平衡 h=O(log n)，有序插入退化成链 h=n-1（实测100个：退化高99 vs 中位建树高6）。Degenerate vs balanced.
- 删除三情况：叶/一子直接接上；双子用后继（右子树最小）替身再删后继。
- 后继/范围查询/kth/LCA 都靠不变量剪枝；validate 必须带 (lo,hi) 区间，只比父子不够。
- 同步小尤 HCI：对话历史按时间/情绪值组织检索，BST 支撑范围查询。HCI link: range queries over emotion scores.
