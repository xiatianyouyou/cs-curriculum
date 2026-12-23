# Problems Day07 最大流与二分匹配 Max Flow & Bipartite Matching
1. CLRS example flow 23; Dinic = Edmonds-Karp on 50 random graphs. 两算法互验。
2. Max-flow = min-cut: brute-force all cuts n<=8 x40; residual-reachable cut capacity = flow x30.
3. Antiparallel edges, disconnected=0, bottleneck, integrality, scale n=2000.
4. Bipartite matching as unit-capacity flow = Kuhn augmenting paths x50; Hall deficiency=2; perfect matching; vertex-disjoint paths via node splitting. Evidence: max_flow.py 13/13.
