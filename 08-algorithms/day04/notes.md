# Day 4 Graph Traversal / 图遍历
- BFS layers = unweighted shortest paths (dist verified vs relaxation on random graph, reached 58/60); parent pointers rebuild one shortest path. BFS分层即无权最短路，父指针回溯路径。
- DFS timestamps obey parenthesis property; a back edge (to a gray ancestor) exists iff directed cycle. DFS时间戳括号结构，回边等价于有向环。
- Topo sort two ways: Kahn indegree peeling (cycle => leftover => None) and reverse DFS finish times; both verified edge-by-edge. 拓扑排序两法：入度剥离与完成时间逆序。
- Bipartite <=> no odd cycle: 2-coloring by BFS, conflict on same-color edge (triangle fails, even cycle passes). 二分图等价无奇环，BFS染色判定。
- Kosaraju SCC: finish order on G, then DFS on reversed G^T; components [[0,1,2],[3,4],[5]] — sink SCCs of G are sources of G^T, so they peel off cleanly. Kosaraju两遍DFS求强连通分量。
- All O(V+E): each vertex enqueued/visited once, each edge scanned once (5000-node BFS visited all). 全部线性时间。
