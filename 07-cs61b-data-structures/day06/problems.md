# Problems — Module 7 Day 06 (AVL)

1. Insert 30,20,10 / 10,20,30 / 30,10,20 / 10,30,20 into empty AVL. Root each time?
   All root 20, via LL/RR/LR/RL respectively. Verified in avl.py.
2. Height bound for n=100? 1.4405*log2(102)-0.3277 ≈ 9.28, so height <= 9ish;
   actual sorted-insert height 7. Unbalanced BST would be 99 (0-indexed depth) / 100 nodes chain.
3. Why do rotations preserve BST order? Rotation only re-parents the middle
   subtree between the two pivots; inorder sequence is unchanged (checked).
4. AVL vs red-black tradeoff? AVL stricter balance -> shallower tree, faster
   search, more rotations on update. RB looser -> fewer rotations, height up
   to 2*log2(n+1). Read-heavy: AVL; write-heavy/library maps: RB.
5. Delete in AVL: why rebalance all the way up, unlike insert which can stop
   after first rotation? Deletion can shrink a subtree and unbalance every
   ancestor; insert rotation restores the subtree's original height.
