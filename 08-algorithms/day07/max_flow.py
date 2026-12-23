"""Day07 Module8: max flow (Edmonds-Karp/Dinic), min cut, bipartite matching.
Residual graph + augmenting paths; max-flow = min-cut; matching as unit flow.
"""
import random
from collections import deque

class Dinic:
    def __init__(self, n):
        self.n=n; self.g=[[] for _ in range(n)]  # edge: [to, cap, rev_index]
    def add(self,u,v,c):
        self.g[u].append([v,c,len(self.g[v])])
        self.g[v].append([u,0,len(self.g[u])-1])
    def bfs(self,s,t):
        self.level=[-1]*self.n; self.level[s]=0; q=deque([s])
        while q:
            u=q.popleft()
            for v,c,_ in self.g[u]:
                if c>0 and self.level[v]<0:
                    self.level[v]=self.level[u]+1; q.append(v)
        return self.level[t]>=0
    def dfs(self,u,t,f):
        if u==t: return f
        while self.it[u]<len(self.g[u]):
            e=self.g[u][self.it[u]]; v,c,rev=e
            if c>0 and self.level[v]==self.level[u]+1:
                d=self.dfs(v,t,min(f,c))
                if d:
                    e[1]-=d; self.g[v][rev][1]+=d; return d
            self.it[u]+=1
        return 0
    def maxflow(self,s,t):
        flow=0
        while self.bfs(s,t):
            self.it=[0]*self.n
            while True:
                f=self.dfs(s,t,10**18)
                if not f: break
                flow+=f
        return flow
    def reachable(self,s):
        seen=[False]*self.n; seen[s]=True; q=deque([s])
        while q:
            u=q.popleft()
            for v,c,_ in self.g[u]:
                if c>0 and not seen[v]: seen[v]=True; q.append(v)
        return seen

def edmonds_karp(n,edges,s,t):
    cap=[[0]*n for _ in range(n)]
    for u,v,c in edges: cap[u][v]+=c
    flow=0
    while True:
        parent=[-1]*n; parent[s]=s; q=deque([s])
        while q and parent[t]<0:
            u=q.popleft()
            for v in range(n):
                if parent[v]<0 and cap[u][v]>0: parent[v]=u; q.append(v)
        if parent[t]<0: break
        aug=10**18; v=t
        while v!=s: aug=min(aug,cap[parent[v]][v]); v=parent[v]
        v=t
        while v!=s: cap[parent[v]][v]-=aug; cap[v][parent[v]]+=aug; v=parent[v]
        flow+=aug
    return flow

def brute_min_cut(n,edges,s,t):
    best=10**18; mids=[i for i in range(n) if i not in (s,t)]
    for mask in range(1<<len(mids)):
        S={s}|{mids[i] for i in range(len(mids)) if mask>>i&1}
        cut=sum(c for u,v,c in edges if u in S and v not in S)
        best=min(best,cut)
    return best

def bipartite_matching(nl,nr,adj):
    # Hopcroft-Karp via Dinic unit capacities; also Kuhn augmenting for cross-check
    N=2+nl+nr; SRC=0; SNK=N-1; d=Dinic(N)
    for i in range(nl): d.add(SRC,1+i,1)
    for j in range(nr): d.add(1+nl+j,SNK,1)
    for i,ns in enumerate(adj):
        for j in ns: d.add(1+i,1+nl+j,1)
    return d.maxflow(SRC,SNK)

def kuhn(nl,nr,adj):
    mt=[-1]*nr
    def try_k(u,seen):
        for v in adj[u]:
            if seen[v]: continue
            seen[v]=True
            if mt[v]<0 or try_k(mt[v],seen): mt[v]=u; return True
        return False
    return sum(try_k(u,[False]*nr) for u in range(nl))

def main():
    checks=[]
    def ck(name,cond): checks.append((name,bool(cond)))
    rng=random.Random(55)
    # 1 CLRS classic example flow=23
    clrs=[(0,1,16),(0,2,13),(1,3,12),(2,1,4),(2,4,14),(3,2,9),(3,5,20),(4,3,7),(4,5,4)]
    d=Dinic(6)
    for u,v,c in clrs: d.add(u,v,c)
    ck("clrs23", d.maxflow(0,5)==23==edmonds_karp(6,clrs,0,5))
    # 2 Dinic == Edmonds-Karp random 50
    ok=True
    for _ in range(50):
        n=rng.randint(4,12); edges=[]
        for u in range(n):
            for v in range(n):
                if u!=v and rng.random()<0.25: edges.append((u,v,rng.randint(1,20)))
        d=Dinic(n)
        for u,v,c in edges: d.add(u,v,c)
        if d.maxflow(0,n-1)!=edmonds_karp(n,edges,0,n-1): ok=False
    ck("dinic=ek 50",ok)
    # 3 max-flow = brute min-cut n<=8 x40
    ok=True
    for _ in range(40):
        n=rng.randint(3,8); edges=[]
        for u in range(n):
            for v in range(n):
                if u!=v and rng.random()<0.3: edges.append((u,v,rng.randint(1,15)))
        d=Dinic(n)
        for u,v,c in edges: d.add(u,v,c)
        if d.maxflow(0,n-1)!=brute_min_cut(n,edges,0,n-1): ok=False
    ck("maxflow=mincut brute40",ok)
    # 4 residual reachable set gives min cut capacity == flow
    ok=True
    for _ in range(30):
        n=10; edges=[(u,v,rng.randint(1,20)) for u in range(n) for v in range(n) if u<v and rng.random()<0.35]
        d=Dinic(n)
        for u,v,c in edges: d.add(u,v,c)
        f=d.maxflow(0,n-1); S=d.reachable(0)
        cut=sum(c for u,v,c in edges if S[u] and not S[v])
        if cut!=f or S[n-1]: ok=False
    ck("reachable cut=flow 30",ok)
    # 5 antiparallel edges handled
    d=Dinic(3); d.add(0,1,5); d.add(1,0,3); d.add(1,2,4); d.add(0,2,2)
    ck("antiparallel", d.maxflow(0,2)==6)
    # 6 disconnected => 0 ; single bottleneck
    d=Dinic(4); d.add(0,1,10); d.add(2,3,10)
    ck("disconnected0", d.maxflow(0,3)==0)
    d=Dinic(3); d.add(0,1,100); d.add(1,2,7)
    ck("bottleneck7", d.maxflow(0,2)==7)
    # 7 bipartite matching flow == Kuhn random 50
    ok=True
    for _ in range(50):
        nl,nr=rng.randint(1,10),rng.randint(1,10)
        adj=[[j for j in range(nr) if rng.random()<0.35] for _ in range(nl)]
        if bipartite_matching(nl,nr,adj)!=kuhn(nl,nr,adj): ok=False
    ck("matching flow=kuhn 50",ok)
    # 8 Hall deficiency example: 3 left share only 2 right => max 2
    ck("hall2", bipartite_matching(3,3,[[0,1],[0,1],[0,1]])==2)
    # 9 perfect matching exists
    ck("perfect", bipartite_matching(4,4,[[0,1],[1,2],[2,3],[3,0]])==4)
    # 10 vertex-disjoint paths (unit caps, node splitting) diamond+cross =2
    # nodes 0..3, split middle nodes 1,2 cap1
    d=Dinic(6)  # 0=s,1=1in,2=1out,3=2in,4=2out,5=t
    d.add(0,1,1); d.add(0,3,1); d.add(1,2,1); d.add(3,4,1); d.add(2,5,1); d.add(4,5,1); d.add(2,3,1)
    ck("vertex-disjoint2", d.maxflow(0,5)==2)
    # 11 scale: layered graph n=2000 edges ~20000 flow sanity + EK agreement small caps skip EK
    n=2000; d=Dinic(n)
    for i in range(n-1):
        for k in (1,7,31):
            if i+k<n: d.add(i,i+k,rng.randint(1,10))
    f=d.maxflow(0,n-1); ck("scale2000 flow>0", f>0)
    # 12 integrality: integer caps => integer flow, flow <= sum source caps
    ok=True
    for _ in range(20):
        n=8; edges=[(u,v,rng.randint(1,9)) for u in range(n) for v in range(n) if u!=v and rng.random()<0.3]
        d=Dinic(n)
        for u,v,c in edges: d.add(u,v,c)
        f=d.maxflow(0,n-1)
        if not isinstance(f,int) or f>sum(c for u,v,c in edges if u==0): ok=False
    ck("integrality+source bound",ok)
    passed=sum(1 for _,c in checks if c)
    for name,c in checks: print(("PASS " if c else "FAIL ")+name)
    print(f"{passed}/{len(checks)}")
    assert passed==len(checks)

if __name__=="__main__": main()
