# Problems Day07
1. Insert 0..99 into 2-3-4 tree; check inorder/invariants/height. Done 17/17 in btree_skiplist.py.
2. Why does height grow only at root? Split pushes middle key up; only root split adds a level, keeping leaves level.
3. Skip list expected levels for n=200? ~log2(200)=7.6 expected max, observed 14 with seed (tail), counts decay geometrically.
4. B-tree delete with borrow/merge/root-shrink; delete-to-empty and random 2000 delete-all. Done 2026-12-23, 23/23 in btree_skiplist.py.
