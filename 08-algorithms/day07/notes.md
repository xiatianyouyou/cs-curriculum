# Day07 Max Flow / 最大流与二分匹配
- Residual graph: forward cap-flow, backward flow (undo). Augment while s-t path exists; no path => reachable set is a min cut, so max-flow = min-cut. Edmonds-Karp BFS shortest augmenting path O(VE^2); Dinic level graph + blocking flow.
- 残量图正边剩容量、反边可撤销；无增广路时可达集就是最小割。EK用BFS找最短增广路，Dinic用分层图一次推满阻塞流。
- Integer capacities => integer max flow. Bipartite matching = source->left cap1, left->right cap1, right->sink cap1; Hall deficiency caps matching. Node splitting (v_in->v_out cap1) turns vertex limits into edge limits.
- 整数容量必有整数最大流；二分匹配就是单位容量流，Hall亏缺决定上限；拆点把点容量变边容量。
