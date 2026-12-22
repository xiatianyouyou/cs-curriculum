# 03-cs50-c — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念

## What I built / 我做了什么

## Where I got stuck / 卡点与解决

## Checkpoint self-check / 过关自测

## Day 1 (2026-12-22) C basics / C 基础
- EN: Declared types, conditionals, loops, functions, arrays of strings, strcmp; compile with gcc -Wall -Wextra before running. Integer division truncates — digit peeling uses %10 then /10.
- 中文：先声明类型再用，编译零警告才跑；整数除法截断是拆数字的机关。情感词打分（同步小尤情感计算）：暖词+1冷词-1，strcmp逐个比。
- Evidence: day01/c_basics.c, 12/12 passed. Problems: day01/problems.md.

## Day 2 (2026-12-22) Arrays & memory / 数组与内存
EN: Arrays are contiguous; a[i] is *(a+i). Arrays carry no length, pass n. malloc/free pair up, NULL after free.
中文：数组是连续内存，a[i] 就是 *(a+i)；数组不带长度，要显式传 n；malloc 与 free 成对，free 后置 NULL。

## Day 3 (2026-12-22) Pointers & strings / 指针与字符串深挖
EN: A string is char* plus the '\0' convention. Pointer difference gives length; strcpy must copy the terminator; strdup mallocs strlen+1 and owns its bytes; swapping char* entries moves pointers, not bytes; pointer-to-pointer writes through two hops.
中文：字符串就是 char* 加 '\0' 约定；指针相减得长度；strcpy 必须连结束符一起拷；strdup 要 malloc(strlen+1) 且独占自己的字节；交换 char* 数组元素只动指针不动字节；二级指针两跳写入。情感词表查找同步小尤情感计算。
Evidence: day03/pointers_strings.c, gcc -Wall -Wextra zero warnings, 13/13. Problems: day03/problems.md.

## Day 4 (2026-12-22) Structs & file IO / 结构体与文件IO
EN: typedef struct bundles fields; -> mutates through a pointer, assignment copies. qsort needs element size and a comparator. Text IO via fprintf/fscanf with EOF check; binary via fwrite/fread; fopen failure is NULL and must be checked before use.
中文：结构体把字段打包，指针用 -> 改原值、赋值是独立拷贝；qsort 要传元素大小和比较函数。文本IO用fprintf/fscanf并查EOF，二进制用fwrite/fread；fopen失败返回NULL，用前必查。情感结构体（效价/唤醒）同步小尤情感计算。
Evidence: day04/structs_files.c, gcc -Wall -Wextra zero warnings, 12/12. Problems: day04/problems.md.

## Day 5 (2026-12-22) Linked lists & hash tables / 链表与哈希
- Node{val,next}; push_front O(1), search O(n), remove relinks then frees. 节点串链，头插快、查找逐个走、删除先接线再释放。
- Hash: djb2 % buckets, chaining handles collisions. 哈希分桶，冲突用链挂住。Evidence: day05/linked_hash.c 12/12.

## Day 6 (2026-12-22) Trees & trie / 树与Trie
- BST: left<node<right, inorder=sorted, height sets search cost; sorted insertion degenerates to a list. 二叉搜索树左小右大，中序即排序，高度决定查找代价；有序插入退化成链表。
- Trie: one node per letter, end-flag separates word from prefix; lookup O(word length). Trie一字母一节点，end标记分清词与前缀，查词只跟词长走。情绪词joy/calm/sad/care同步小尤情感计算。Evidence: day06/tree_trie.c 12/12.

## Day 7 (2026-12-22) Module 3 checkpoint / 模块3收尾检查点
- Integrated: emotion-word counting (struct+strcmp), qsort by valence, realloc-doubling dynamic array, linked list, djb2 hash, BST inorder, trie word-vs-prefix, file roundtrip, strdup ownership. 综合检查点：结构体计数、qsort、动态数组扩容、链表、哈希、BST中序、Trie、文件往返、strdup独占。情绪词同步小尤情感计算。
- Evidence: day07/checkpoint.c, gcc -Wall -Wextra zero warnings, 13/13. Problems: day07/problems.md. Module 3 checkpoint passed; next module 5 linear algebra after module 4 wraps.
