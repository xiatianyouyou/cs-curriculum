# Day 7 Problems — Module 3 checkpoint / 模块3收尾检查点

1. Emotion counting: sentence joy/care/joy/sad/joy/calm over joy(3) calm(2) sad(-3) care(2) fear(-2).
   Counts: joy=3, sad=1, fear=0; weighted score = 9+2-3+2 = 10. ✓ in checkpoint.c
2. qsort by valence: -3 (sad) first, 3 (joy) last; comparator returns a-b, element size passed explicitly.
3. Dynamic array: cap 2→4→8 via realloc doubling, len 5, squares 1..25. Amortized O(1) append.
4. Linked list push_front x3: head is last pushed (care), len 3; free walks next before freeing.
5. Hash djb2: deterministic, joy != sad bucket seed; collisions handled by chaining (day05).
6. BST insert 3,-3,2,-2,0: inorder -3,-2,0,2,3 (sorted). Duplicate valence would be dropped by design here.
7. Trie care/calm: "car" is a live prefix but not a word; "careful" walks off the trie. End-flag decides.
8. File roundtrip joy/3 via fprintf/fscanf==2; strdup copy mutated without touching original (ownership).
Checkpoint verdict: module 3 core (types/loops/functions, arrays/memory, pointers/strings,
structs/file IO, linked list/hash, BST/trie) integrated and passing 13/13, zero warnings.
