"""Day 5 module 8: shortest paths. Dijkstra / Bellman-Ford / Floyd-Warshall / DAG-SP.
Checks cross-validate each algorithm against brute force or each other."""
import heapq, random
INF = float('inf')

def dijkstra(adj, s):
    dist = [INF]*len(adj); dist[s] = 0; prev = [-1]*len(adj)
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w; prev[v] = u
                heapq.heappush(pq, (dist[v], v))
    return dist, prev

def bellman_ford(n, edges, s):
    dist = [INF]*n; dist[s] = 0
    for _ in range(n-1):
        changed = False
        for u, v, w in edges:
            if dist[u] < INF and dist[u]+w < dist[v]:
                dist[v] = dist[u]+w; changed = True
        if not changed: break
    neg = any(dist[u] < INF and dist[u]+w < dist[v] for u, v, w in edges)
    return dist, neg

def floyd(n, edges):
    d = [[INF]*n for _ in range(n)]
    for i in range(n): d[i][i] = 0
    for u, v, w in edges: d[u][v] = min(d[u][v], w)
    for k in range(n):
        for i in range(n):
            dik = d[i][k]
            if dik == INF: continue
            for j in range(n):
                if dik + d[k][j] < d[i][j]: d[i][j] = dik + d[k][j]
    return d

def dag_sp(n, edges, s):
    adj = [[] for _ in range(n)]; indeg = [0]*n
    for u, v, w in edges: adj[u].append((v, w)); indeg[v] += 1
    from collections import deque
    q = deque([i for i in range(n) if indeg[i] == 0]); topo = []
    while q:
        u = q.popleft(); topo.append(u)
        for v, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    dist = [INF]*n; dist[s] = 0
    for u in topo:
        if dist[u] < INF:
            for v, w in adj[u]: dist[v] = min(dist[v], dist[u]+w)
    return dist

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

random.seed(53)
# 1-3: Dijkstra == Bellman-Ford == Floyd row on random nonneg graphs
ok1 = ok2 = True
for _ in range(30):
    n = 12; edges = []
    for u in range(n):
        for v in range(n):
            if u != v and random.random() < 0.25:
                edges.append((u, v, random.randint(1, 20)))
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w))
    d1, _ = dijkstra(adj, 0)
    d2, neg = bellman_ford(n, edges, 0)
    d3 = floyd(n, edges)[0]
    ok1 &= (d1 == d2 and not neg); ok2 &= (d1 == d3)
chk("dijkstra==bellman-ford x30", ok1)
chk("dijkstra==floyd row x30", ok2)

# 4: negative edges, no neg cycle: BF correct, Dijkstra can fail (counterexample)
edges = [(0,1,1),(0,2,4),(1,2,-3)]  # true dist to 2 = -2 via 1
d, neg = bellman_ford(3, edges, 0)
chk("BF negative edge dist=[0,1,-2]", d == [0,1,-2] and not neg)
adj = [[(1,1),(2,4)],[(2,-3)],[]]
# classic Dijkstra failure needs extraction order trap:
edges2 = [(0,1,2),(0,2,3),(1,3,1),(2,1,-2)]  # true: 1 via2 =1, 3=2 ; dijkstra settles 1=2 first
d, _ = bellman_ford(4, edges2, 0)
chk("BF trap graph dist=[0,1,3,2]", d == [0,1,3,2])
adj2 = [[(1,2),(2,3)],[(3,1)],[(1,-2)],[]]
def dijkstra_settled(adj, s):  # classic: popped = finalized forever
    dist = [INF]*len(adj); dist[s] = 0; done = [False]*len(adj)
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if done[u]: continue
        done[u] = True
        for v, w in adj[u]:
            if not done[v] and dist[u]+w < dist[v]:
                dist[v] = dist[u]+w; heapq.heappush(pq, (dist[v], v))
    return dist
dd = dijkstra_settled(adj2, 0)
chk("settled dijkstra fails w/ neg edge (dist3=3!=2)", dd[3] == 3)
dl, _ = dijkstra(adj2, 0)
chk("lazy re-relax variant recovers here (no settle)", dl[3] == 2)

# 5: negative cycle detection
d, neg = bellman_ford(3, [(0,1,1),(1,2,-2),(2,1,1)], 0)
chk("negative cycle detected", neg)
d, neg = bellman_ford(4, [(0,1,1),(2,3,-5),(3,2,1)], 0)  # unreachable neg cycle
chk("unreachable neg cycle not flagged", not neg)

# 6: DAG shortest path with negatives == BF
ok = True
for _ in range(30):
    n = 14; edges = [(u, v, random.randint(-5, 15)) for u in range(n) for v in range(u+1, n) if random.random() < 0.3]
    ok &= dag_sp(n, edges, 0) == bellman_ford(n, edges, 0)[0]
chk("dag-sp==BF x30 (negatives ok)", ok)

# 7: triangle inequality / optimality certificate on random graph
n = 20; edges = [(u, v, random.randint(1, 9)) for u in range(n) for v in range(n) if u != v and random.random() < 0.2]
adj = [[] for _ in range(n)]
for u, v, w in edges: adj[u].append((v, w))
dist, prev = dijkstra(adj, 0)
chk("optimality: dist[v]<=dist[u]+w all edges",
    all(dist[v] <= dist[u]+w for u, v, w in edges if dist[u] < INF))
# path reconstruction cost matches dist
t = max((i for i in range(n) if dist[i] < INF), key=lambda i: dist[i])
wmap = {(u, v): w for u, v, w in edges}; cost = 0; cur = t
while prev[cur] != -1: cost += wmap[(prev[cur], cur)]; cur = prev[cur]
chk("reconstructed path cost == dist", cost == dist[t] and cur == 0)

# 8: Floyd all-pairs symmetric on undirected graph + zero diagonal
n = 10; edges = []
for u in range(n):
    for v in range(u+1, n):
        if random.random() < 0.4:
            w = random.randint(1, 15); edges += [(u, v, w), (v, u, w)]
D = floyd(n, edges)
chk("floyd undirected symmetric, diag 0",
    all(D[i][j] == D[j][i] for i in range(n) for j in range(n)) and all(D[i][i] == 0 for i in range(n)))

# 9: scale: Dijkstra 20000 nodes sparse
n = 20000; adj = [[] for _ in range(n)]
for u in range(n-1):
    adj[u].append((u+1, 1))
    if u+7 < n: adj[u].append((u+7, 5))
dist, _ = dijkstra(adj, 0)
chk("dijkstra 20k nodes, dist[-1] optimal<=19999", dist[-1] < 19999 and dist[7] == 5)

# 10: potentials idea (Johnson seed): reduced costs nonneg after BF potentials
edges = [(0,1,2),(0,2,3),(1,3,1),(2,1,-2),(2,3,4)]
h, _ = bellman_ford(4, edges, 0)
chk("reduced costs w+h[u]-h[v] >= 0", all(w + h[u] - h[v] >= 0 for u, v, w in edges))

for name, ok in checks: print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} checks passed")
assert all(ok for _, ok in checks)
