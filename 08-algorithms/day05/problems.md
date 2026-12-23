# Day 5 Problems / 习题
1. Why V-1 rounds in Bellman-Ford? 为何V-1轮？
   A shortest simple path uses at most V-1 edges; round i fixes paths of <=i edges. 简单路至多V-1条边。
2. Dijkstra with zero-weight edges? 零权边？
   Fine: popped min still final since alternatives add >=0. 可以，非负即可。
3. Negative cycle unreachable from s? 不可达负环？
   BF from s does not flag it (dist stays INF); add super-source with 0 edges to detect anywhere. 不报；加超级源全检。
4. Floyd order of loops? Floyd循环顺序？
   k outermost: DP state is intermediate set; swapping breaks the invariant. k必须最外层。
