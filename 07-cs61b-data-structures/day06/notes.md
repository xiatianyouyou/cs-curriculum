# Module 7 Day 06 — AVL Balanced BST / AVL平衡二叉搜索树

## English
- Plain BST is O(h); sorted insertion degenerates to a chain (day05: height 99 for 100 keys). Balancing keeps h = O(log n) by restructuring locally.
- AVL invariant: at every node |height(left) - height(right)| <= 1. This bounds height <= 1.4405*log2(n+2) - 0.3277.
- Rotations are the only repair tool and preserve inorder sequence: LL -> right rotation, RR -> left rotation, LR -> left-then-right, RL -> right-then-left. Decide by balance factor sign of node and child.
- Insert/delete recurse as in BST, then rebalance on the way back up, updating stored heights bottom-up.
- Verified: sorted 0..99 height 7 (vs 99 unbalanced), random 1000 keys height 12, delete-half and delete-all keep invariant and order (18/18).
- Red-black trees relax the invariant (root black, no red-red, equal black-height) for fewer rotations on insert/delete, height <= 2*log2(n+1); Java TreeMap / C++ std::map use them. AVL is stricter: faster lookup, more rotation work.

## 中文
- 普通BST复杂度是O(h)，有序插入退化成链（第5天100键高99）。平衡靠局部重构把h压回O(log n)。
- AVL不变量：每个节点左右子树高度差绝对值<=1，由此高度<=1.4405*log2(n+2)-0.3277。
- 旋转是唯一修复手段且保持中序不变：LL右旋、RR左旋、LR先左后右、RL先右后左；看节点与孩子的平衡因子符号定型。
- 插入/删除先按BST递归，再回溯路上逐层更新高度并再平衡。
- 验证：有序0..99高7（未平衡99），随机1000键高12，删一半/删光不变量与顺序都保持（18/18）。
- 红黑树放宽不变量（根黑、无红红、黑高相等），插入删除旋转更少，高度<=2*log2(n+1)，Java TreeMap、C++ std::map用它；AVL更严，查找更快、旋转更多。
