# Day07 B-Tree & Skip List / B树与跳表

## English
- B-tree (2-3-4): each node holds 1-3 keys, splits on overflow promoting the middle key; height grows only at the root, so all leaves share one depth. Fanout 4 halves height vs binary (log4 1e6 ~10 vs log2 ~20 page reads) - why databases use B-trees on disk.
- Skip list: sorted linked list + probabilistic express lanes; each node promoted with p=1/2 per level, expected O(log n) search, no rotations, easy concurrent variants.
- Verified: 17/17 (inorder, invariants, heights 5/100 keys and 5/1000 keys, geometric level decay 200/98/55/27).

## 中文
- B树（2-3-4）：每节点1-3个键，溢出时分裂并上提中间键；树高只在根分裂时增长，所有叶子同深。扇出4使高度减半（log4 1e6≈10 对 log2≈20 次读页），这是数据库用B树的原因。
- 跳表：有序链表加概率快车道，每节点以1/2概率逐层晋升，期望O(log n)查找，无旋转，易做并发版。
- 验证17/17（中序、不变量、100键高5、1000键高5、层数几何衰减200/98/55/27）。

## Delete addendum / 删除补记 (2026-12-23)
- English: B-tree delete (CLRS t=2) added, clearing the day47-50 outstanding item. Before descending into a 1-key child, fill it: borrow through the parent from a sibling with >=2 keys, else merge with a sibling plus the separating key. Internal keys are replaced by predecessor/successor when that side has >=2 keys, else merged down. Height shrinks only at the root. Verified 23/23: delete evens, delete-to-empty (height 5->0), random 2000 insert + delete-all checked every 200 steps, reinsert after empty.
- 中文：B树删除（CLRS t=2）已补，清除第47–50天挂账。下降到只有1个键的子节点前先填充：向有≥2键的兄弟借键（经父节点中转），否则与兄弟加分隔键合并。内部键在某侧≥2键时用前驱/后继替换，否则合并下沉。树高只在根处收缩。验证23/23：删偶数、删到空（高5→0）、随机2000键插入后全删每200步查不变量、删空后重插。
