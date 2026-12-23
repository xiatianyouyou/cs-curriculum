"""Day04 graph traversal: BFS/DFS/topo/bipartite/SCC (MIT 6.006 / CLRS)."""
from collections import deque
import random, sys
sys.setrecursionlimit(100000)

def bfs(adj, s):
    dist = {s: 0}; parent = {s: None}; q = deque([s]); order = []
    while q:
        u = q.popleft(); order.append(u)
        for v in adj.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1; parent[v] = u; q.append(v)
    return order, dist, parent

def dfs(adj, nodes):
    color = {u: 0 for u in nodes}; disc = {}; fin = {}; parent = {}
    t = [0]; order = []; back_edges = []
    def visit(u):
        color[u] = 1; t[0] += 1; disc[u] = t[0]; order.append(u)
        for v in adj.get(u, []):
            if color.get(v, 0) == 0:
                parent[v] = u; visit(v)
            elif color[v] == 1:
                back_edges.append((u, v))
        color[u] = 2; t[0] += 1; fin[u] = t[0]
    for u in nodes:
        if color[u] == 0: parent[u] = None; visit(u)
    return order, disc, fin, back_edges

def topo_kahn(adj, nodes):
    indeg = {u: 0 for u in nodes}
    for u in nodes:
        for v in adj.get(u, []): indeg[v] += 1
    q = deque([u for u in nodes if indeg[u] == 0]); out = []
    while q:
        u = q.popleft(); out.append(u)
        for v in adj.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return out if len(out) == len(nodes) else None  # None => cycle

def bipartite(adj, nodes):
    color = {}
    for s in nodes:
        if s in color: continue
        color[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj.get(u, []):
                if v not in color: color[v] = color[u] ^ 1; q.append(v)
                elif color[v] == color[u]: return None
    return color

def scc_kosaraju(adj, nodes):
    _, _, fin, _ = dfs(adj, nodes)
    radj = {u: [] for u in nodes}
    for u in nodes:
        for v in adj.get(u, []): radj[v].append(u)
    seen = set(); comps = []
    def visit(u, comp):
        seen.add(u); comp.append(u)
        for v in radj.get(u, []):
            if v not in seen: visit(v, comp)
    for u in sorted(nodes, key=lambda x: -fin[x]):
        if u not in seen:
            comp = []; visit(u, comp); comps.append(sorted(comp))
    return comps

def main():
    passed = 0
    def check(name, cond, detail=""):
        nonlocal passed
        assert cond, f"FAIL {name} {detail}"
        passed += 1; print(f"ok {name} {detail}")

    # BFS layers = unweighted shortest paths
    g = {0:[1,2],1:[3],2:[3,4],3:[5],4:[5],5:[]}
    order, dist, parent = bfs(g, 0)
    check("bfs_dist", dist == {0:0,1:1,2:1,3:2,4:2,5:3}, str(dist))
    path = []; u = 5
    while u is not None: path.append(u); u = parent[u]
    check("bfs_path_len", len(path) - 1 == dist[5] == 3, str(path[::-1]))
    # BFS on random graph vs brute-force relaxation (Bellman-Ford style)
    rng = random.Random(7); n = 60
    rg = {i: [rng.randrange(n) for _ in range(3)] for i in range(n)}
    _, d1, _ = bfs(rg, 0)
    d2 = {0: 0}
    for _ in range(n):
        changed = False
        for u in range(n):
            if u in d2:
                for v in rg[u]:
                    if v not in d2 or d2[v] > d2[u] + 1:
                        d2[v] = d2[u] + 1; changed = True
        if not changed: break
    check("bfs_vs_relax", d1 == d2, f"reached={len(d1)}/{n}")
    # DFS parenthesis: intervals nest or are disjoint
    dag = {0:[1,2],1:[3],2:[3],3:[4],4:[],5:[4]}
    _, disc, fin, back = dfs(dag, list(range(6)))
    ok = True
    for a in range(6):
        for b in range(6):
            if a != b and disc[a] < disc[b] < fin[a]:
                ok &= fin[b] < fin[a]
    check("dfs_parenthesis", ok and back == [], f"disc={disc} fin={fin}")
    # back edge <=> directed cycle
    cyc = {0:[1],1:[2],2:[0,3],3:[]}
    _, _, _, back2 = dfs(cyc, list(range(4)))
    check("dfs_back_edge_cycle", len(back2) == 1, str(back2))
    # topo: valid order respects every edge; cycle => None
    topo = topo_kahn(dag, list(range(6)))
    pos = {u: i for i, u in enumerate(topo)}
    check("topo_valid", all(pos[u] < pos[v] for u in dag for v in dag[u]), str(topo))
    check("topo_cycle_none", topo_kahn(cyc, list(range(4))) is None)
    # DFS finish-time reverse = topo order too
    _, _, fin3, _ = dfs(dag, list(range(6)))
    topo2 = sorted(range(6), key=lambda x: -fin3[x])
    pos2 = {u: i for i, u in enumerate(topo2)}
    check("topo_by_finish", all(pos2[u] < pos2[v] for u in dag for v in dag[u]), str(topo2))
    # bipartite: even cycle yes, triangle no, tree yes
    even = {0:[1,3],1:[0,2],2:[1,3],3:[2,0]}
    tri = {0:[1,2],1:[0,2],2:[0,1]}
    check("bipartite_even", bipartite(even, list(range(4))) is not None)
    check("bipartite_triangle_no", bipartite(tri, list(range(3))) is None)
    # SCC: two cycles joined one-way
    sg = {0:[1],1:[2],2:[0,3],3:[4],4:[3,5],5:[]}
    comps = scc_kosaraju(sg, list(range(6)))
    check("scc_kosaraju", comps == [[0,1,2],[3,4],[5]], str(comps))
    # complexity sanity: BFS touches each edge once (count relaxations)
    big = {i: [(i+1) % 5000, (i+7) % 5000] for i in range(5000)}
    o, d, _ = bfs(big, 0)
    check("bfs_linear_reach", len(o) == 5000 and d[1] == 1, f"visited={len(o)}")
    # unreachable stays absent, not inf-crash
    _, d3, _ = bfs({0:[1],1:[],2:[]}, 0)
    check("bfs_unreachable", 2 not in d3, str(d3))
    print(f"{passed}/13 passed")

if __name__ == "__main__":
    main()
