# Day08 Trie & Union-Find / Trie前缀树与并查集

## English
- Trie: each node is a prefix; search/prefix cost O(word length), independent of dictionary size. Shared prefixes share nodes (7 words, 37 chars -> 23 non-root nodes). Node count field gives prefix counts and safe delete (prune only when count hits 0); is_end separates "app" the word from "appl" the mere prefix. Autocomplete = walk to prefix node + DFS.
- Union-Find: parent forest; find with path compression + union by size gives amortized alpha(n) (inverse Ackermann, <=4 in practice) per op. Components counter decrements only on a real merge. Kruskal MST = sort edges + union-find cycle test (hand graph MST weight 13 verified).
- Module 7 wrap: array (index) / linked list (splice) / hash (key) / heap (min) / BST-AVL-B-tree (ordered) / skip list (probabilistic ordered) / trie (prefix) / union-find (connectivity) — pick by the query you must answer fast.

## 中文
- Trie：每个节点是一个前缀；查词/查前缀 O(词长)，与词典大小无关。共享前缀共享节点（7词37字符→23个非根节点）。节点 count 给出前缀计数与安全删除（count归零才剪枝）；is_end 区分词与纯前缀。自动补全=走到前缀节点再 DFS。
- 并查集：父指针森林；路径压缩+按大小合并，均摊 alpha(n)（反阿克曼，实际≤4）。连通块计数只在真合并时减一。Kruskal 最小生成树=边排序+并查集判环（手算图 MST 权重13已验）。
- 模块7收尾：数组（下标）/链表（拼接）/哈希（键）/堆（最小）/BST-AVL-B树（有序）/跳表（概率有序）/Trie（前缀）/并查集（连通）——按要快答的查询选结构。
