# Day 6 problems — trees & trie
1. Insert 5,3,8,1,4,7,9 into a BST; give root, height, inorder. (5, 3, 1 3 4 5 7 8 9)
2. Why does sorted insertion degenerate a BST to a list? Height for 1,2,3,4? (each goes right; height 4)
3. Trie with joy/calm/sad/care: is "car" a word? a prefix? ("car" no word, "ca" live prefix)
4. BST search cost vs height; trie lookup cost vs word length.
Evidence: tree_trie.c, gcc -Wall -Wextra zero warnings, 12/12.
