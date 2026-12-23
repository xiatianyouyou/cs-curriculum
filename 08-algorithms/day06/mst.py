"""Module 8 day06: MST - Kruskal / Prim / Boruvka, cut & cycle properties."""
import heapq, random

class DSU:
    def __init__(self,n): self.p=list(range(n)); self.r=[0]*n
    def find(self,x):
        while self.p[x]!=x:
            self.p[x]=self.p[self.p[x]]; x=self.p[x]
        return x
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a==b: return False
        if self.r[a]<self.r[b]: a,b=b,a
        self.p[b]=a
        if self.r[a]==self.r[b]: self.r[a]+=1
        return True

def kruskal(n,edges):
    d=DSU(n); out=[]
    for w,u,v in sorted(edges):
        if d.union(u,v): out.append((w,u,v))
        if len(out)==n-1: break
    return out

def prim(n,edges):
    adj=[[] for _ in range(n)]
    for w,u,v in edges: adj[u].append((w,v)); adj[v].append((w,u))
    seen=[False]*n; seen[0]=True; pq=[(w,0,v) for w,v in adj[0]]; heapq.heapify(pq); out=[]
    while pq and len(out)<n-1:
        w,u,v=heapq.heappop(pq)
        if seen[v]: continue
        seen[v]=True; out.append((w,u,v))
        for w2,to in adj[v]:
            if not seen[to]: heapq.heappush(pq,(w2,v,to))
    return out

def boruvka(n,edges):
    d=DSU(n); out=[]; comps=n
    while comps>1:
        best={}
        for w,u,v in edges:
            ru,rv=d.find(u),d.find(v)
            if ru==rv: continue
            for r in (ru,rv):
                if r not in best or w<best[r][0]: best[r]=(w,u,v)
        added=0
        for w,u,v in best.values():
            if d.union(u,v): out.append((w,u,v)); added+=1; comps-=1
        if added==0: break
    return out

def brute(n,edges):
    from itertools import combinations
    best=None
    for combo in combinations(edges,n-1):
        d=DSU(n); ok=all(d.union(u,v) for w,u,v in combo)
        if ok:
            s=sum(w for w,_,_ in combo)
            if best is None or s<best: best=s
    return best

def total(t): return sum(w for w,_,_ in t)
checks=[]
def ck(name,cond): checks.append((name,bool(cond))); print(("PASS" if cond else "FAIL"),name)

random.seed(54)
# 1 three algorithms agree on random connected graphs (distinct weights)
ok=True
for _ in range(50):
    n=random.randint(2,14)
    edges=[(random.random()*100+i, i, i+1) for i in range(n-1)]  # spine, unique-ish
    seen=set()
    for _ in range(n*2):
        u,v=random.sample(range(n),2)
        if (min(u,v),max(u,v)) in seen: continue
        seen.add((min(u,v),max(u,v))); edges.append((random.random()*100,u,v))
    # make weights globally distinct
    edges=[(w+idx*1e-6,u,v) for idx,(w,u,v) in enumerate(edges)]
    if not (total(kruskal(n,edges))==total(prim(n,edges))==total(boruvka(n,edges))): ok=False
ck("kruskal=prim=boruvka 50 random graphs",ok)

# 2 brute force small
ok=True
for _ in range(30):
    n=6; edges=[]
    for u in range(n):
        for v in range(u+1,n):
            if random.random()<0.6: edges.append((random.randint(1,20),u,v))
    # ensure connected via spine
    edges+=[(random.randint(1,20),i,i+1) for i in range(n-1)]
    if total(kruskal(n,edges))!=brute(n,edges): ok=False
ck("kruskal=brute force n=6 x30",ok)

# 3 known example CLRS-ish
edges=[(4,0,1),(8,0,7),(8,1,2),(11,1,7),(7,2,3),(4,2,5),(2,2,8),(9,3,4),(14,3,5),(10,4,5),(2,5,6),(1,6,7),(6,6,8),(7,7,8)]
ck("CLRS example MST weight 37", total(kruskal(9,edges))==37 and total(prim(9,edges))==37)

# 4 cut property: lightest edge crossing a cut is in some MST (distinct weights -> in the MST)
ok=True
for _ in range(30):
    n=10; edges=[(random.random(),i,i+1) for i in range(n-1)]
    for _ in range(20):
        u,v=random.sample(range(n),2); edges.append((random.random(),u,v))
    edges=[(w+idx*1e-7,u,v) for idx,(w,u,v) in enumerate(edges)]
    mst={(min(u,v),max(u,v)) for w,u,v in kruskal(n,edges)}
    S=set(random.sample(range(n),4))
    cross=[(w,u,v) for w,u,v in edges if (u in S)!=(v in S)]
    w,u,v=min(cross)
    if (min(u,v),max(u,v)) not in mst: ok=False
ck("cut property: min crossing edge in MST x30",ok)

# 5 cycle property: heaviest edge on any cycle not in MST (distinct)
ok=True
for _ in range(30):
    n=8; edges=[(random.random(),i,i+1) for i in range(n-1)]+[(random.random(),0,n-1)]
    edges=[(w+idx*1e-7,u,v) for idx,(w,u,v) in enumerate(edges)]
    mst={(min(u,v),max(u,v)) for w,u,v in kruskal(n,edges)}
    w,u,v=max(edges)
    if (min(u,v),max(u,v)) in mst: ok=False
ck("cycle property: max cycle edge excluded x30",ok)

# 6 MST has n-1 edges, acyclic, connected
n=12; edges=[(random.random(),i,i+1) for i in range(n-1)]+[(random.random(),*random.sample(range(n),2)) for _ in range(30)]
t=kruskal(n,edges); d=DSU(n)
ck("n-1 edges acyclic connected", len(t)==n-1 and all(d.union(u,v) for w,u,v in t) and len({d.find(i) for i in range(n)})==1)

# 7 disconnected -> forest, fewer edges (kruskal), prim stops
edges=[(1,0,1),(2,2,3)]
ck("disconnected forest", len(kruskal(4,edges))==2 and len(prim(4,edges))==1)

# 8 negative weights fine for MST (unlike Dijkstra)
edges=[(-5,0,1),(1,1,2),(10,0,2)]
ck("negative weights MST=-4", total(kruskal(3,edges))==-4)

# 9 equal weights: weight still optimal, tree may differ
edges=[(1,0,1),(1,1,2),(1,0,2),(1,2,3)]
ck("equal weights total optimal", total(kruskal(4,edges))==3==total(prim(4,edges)))

# 10 second-best / sensitivity: max edge on path swap (replacement edge >=)
# For each non-MST edge, its weight >= max edge on MST path (else swap improves)
def path_max(n,tree,s,t):
    adj=[[] for _ in range(n)]
    for w,u,v in tree: adj[u].append((v,w)); adj[v].append((u,w))
    stack=[(s,-1,0)]
    while stack:
        x,p,mx=stack.pop()
        if x==t: return mx
        for to,w in adj[x]:
            if to!=p: stack.append((to,x,max(mx,w)))
ok=True
for _ in range(30):
    n=10; edges=[(random.random(),i,i+1) for i in range(n-1)]+[(random.random(),*random.sample(range(n),2)) for _ in range(25)]
    tree=kruskal(n,edges); tset={(min(u,v),max(u,v)) for w,u,v in tree}
    for w,u,v in edges:
        if (min(u,v),max(u,v)) not in tset and w < path_max(n,tree,u,v)-1e-12: ok=False
ck("non-MST edge >= max on tree path (optimality cert) x30",ok)

# 11 scale
n=5000; edges=[(random.random(),i,i+1) for i in range(n-1)]+[(random.random(),*random.sample(range(n),2)) for _ in range(20000)]
ck("scale n=5000 kruskal=prim", abs(total(kruskal(n,edges))-total(prim(n,edges)))<1e-6)

# 12 DSU union-find correctness vs naive components
d=DSU(6); d.union(0,1); d.union(1,2); d.union(3,4)
ck("DSU components", d.find(0)==d.find(2) and d.find(3)==d.find(4) and d.find(0)!=d.find(3) and not d.union(0,2))

print(f"\n{sum(c for _,c in checks)}/{len(checks)} passed")
assert all(c for _,c in checks)
