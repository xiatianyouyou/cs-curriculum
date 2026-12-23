# Day 4 Problems / 习题
1. Why does BFS need a queue, not a stack, for shortest paths? 用栈会变成什么？
   Queue processes in nondecreasing dist, so first visit is shortest; stack = DFS, first visit arbitrary. 队列保证距离非降，栈即DFS。
2. DAG longest path in O(V+E)? DAG最长路？
   Topo order + relax edges in that order; no cycles so one pass suffices (negatives fine). 拓扑序一遍松弛。
3. Why does Kosaraju process G^T in decreasing finish time? 为何按完成时间降序？
   Highest finish vertex lies in a source SCC of G^T (= sink of G); its G^T-DFS cannot escape the component. 最高完成时间在G^T源分量内，搜索不外溢。
4. Detect odd cycle / bipartite with DFS colors? DFS判二分？
   Color by depth parity; an edge joining same parity closes an odd cycle. 按深度奇偶染色，同色边即奇环。
