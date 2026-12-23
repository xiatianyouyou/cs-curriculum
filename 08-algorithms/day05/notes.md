# Day 5: Shortest Paths / 最短路
- Relaxation 松弛: dist[v]=min(dist[v],dist[u]+w). All algorithms differ only in edge order. 所有算法只差松弛顺序。
- Dijkstra O((V+E)logV): nonneg weights; popped min is final because any other path adds >=0. 非负权，取出最小即定死。
- Bellman-Ford O(VE): relax all edges V-1 rounds (longest simple path has V-1 edges); one more improving round = reachable negative cycle. 负边可用，第V轮还能降=负环。
- DAG-SP O(V+E): topo order, one pass, negatives fine. 拓扑序一遍。
- Floyd-Warshall O(V^3): DP over allowed intermediate set {0..k}. 中间点集合逐个放开。
- Potentials/Johnson seed: h from BF makes reduced costs w+h[u]-h[v]>=0, then Dijkstra per source. 势函数把负边变非负。
- Gotcha 卡点: lazy-deletion Dijkstra without a settled set can re-relax and accidentally recover on some negative graphs; the textbook failure is the settle-on-pop version. 失效的是取出定死版。
