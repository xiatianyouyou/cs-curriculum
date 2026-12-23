# Day06 MST / 最小生成树
- Cut property: lightest edge crossing any cut is safe. Cycle property: heaviest edge on a cycle is never needed. Kruskal = sort + DSU skip cycles; Prim = grow one tree with a heap (like Dijkstra but key=edge weight, not path); Boruvka = each component grabs its cheapest outgoing edge, components at least halve.
- 切割性质：跨切割最轻边安全；环性质：环上最重边永不需要。Kruskal排序+并查集避环；Prim一棵树用堆扩张（像Dijkstra但键是边权不是路径长）；Boruvka每分量抓最便宜出边，分量至少减半。
- Negative weights fine; disconnected -> minimum spanning forest. Optimality certificate: every non-tree edge >= max edge on tree path.
- 负权没问题；不连通得最小生成森林。最优证书：非树边不小于树路径最大边。
