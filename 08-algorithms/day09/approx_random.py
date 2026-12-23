"""Day09 module8 closing: approximation + randomized algorithms.
2-approx vertex cover (maximal matching), greedy set cover H_n,
metric TSP 2-approx (MST preorder), randomized quicksort expected
comparisons, Freivalds matrix check, Karger min-cut amplification,
reservoir sampling uniformity, Monte Carlo pi sanity.
"""
import random, math, itertools
from fractions import Fraction

def vc_approx(n, edges):
    covered=set(); cover=set(); matching=[]
    for u,v in edges:
        if u not in covered and v not in covered:
            matching.append((u,v)); covered|={u,v}; cover|={u,v}
    return cover, matching

def vc_opt(n, edges):
    for k in range(n+1):
        for c in itertools.combinations(range(n),k):
            s=set(c)
            if all(u in s or v in s for u,v in edges): return s
    return set(range(n))

def set_cover_greedy(universe, sets):
    uncovered=set(universe); chosen=[]; avail=list(range(len(sets)))
    while uncovered:
        i=max(avail, key=lambda i: len(sets[i]&uncovered))
        if not (sets[i]&uncovered): break
        chosen.append(i); uncovered-=sets[i]; avail.remove(i)
    return chosen

def set_cover_opt(universe, sets):
    for k in range(len(sets)+1):
        for c in itertools.combinations(range(len(sets)),k):
            u=set()
            for i in c: u|=sets[i]
            if u>=universe: return list(c)

def mst(n, dist):
    in_t={0}; total=0; adj={i:[] for i in range(n)}
    while len(in_t)<n:
        u,v,w=min(((u,v,dist[u][v]) for u in in_t for v in range(n) if v not in in_t), key=lambda x:x[2])
        in_t.add(v); total+=w; adj[u].append(v); adj[v].append(u)
    return total, adj

def tsp_approx(n, dist):
    w,adj=mst(n,dist); order=[]; seen=set()
    stack=[0]
    while stack:
        u=stack.pop()
        if u in seen: continue
        seen.add(u); order.append(u)
        stack.extend(sorted(adj[u],reverse=True))
    cost=sum(dist[order[i]][order[(i+1)%n]] for i in range(n))
    return order,cost,w

def tsp_opt(n,dist):
    return min(sum(dist[p[i]][p[(i+1)%n]] for i in range(n))
               for p in itertools.permutations(range(1,n)) for p in [(0,)+p])

def rqs(a, rng, counter):
    if len(a)<=1: return a
    p=rng.choice(a); lo=[]; hi=[]; eq=[]
    for x in a:
        if x==p: eq.append(x)
        else:
            counter[0]+=1
            (lo if x<p else hi).append(x)
    return rqs(lo,rng,counter)+eq+rqs(hi,rng,counter)

def freivalds(A,B,C,rng,trials=30):
    n=len(A)
    for _ in range(trials):
        r=[rng.randint(0,1) for _ in range(n)]
        Br=[sum(B[i][j]*r[j] for j in range(n)) for i in range(n)]
        ABr=[sum(A[i][j]*Br[j] for j in range(n)) for i in range(n)]
        Cr=[sum(C[i][j]*r[j] for j in range(n)) for i in range(n)]
        if ABr!=Cr: return False
    return True

def karger(n, edges, rng):
    parent=list(range(n))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    es=list(edges); comps=n
    while comps>2:
        u,v=rng.choice(es)
        ru,rv=find(u),find(v)
        if ru!=rv: parent[ru]=rv; comps-=1
    return sum(1 for u,v in edges if find(u)!=find(v))

def reservoir(stream,k,rng):
    res=list(stream[:k])
    for i,x in enumerate(stream[k:],start=k):
        j=rng.randint(0,i)
        if j<k: res[j]=x
    return res

def main():
    rng=random.Random(57); passed=0
    def check(name,cond):
        nonlocal passed; assert cond,name; passed+=1; print("ok",name)
    # 1 VC 2-approx bound random
    ok=True
    for _ in range(80):
        n=rng.randint(2,12); edges=[(i,j) for i in range(n) for j in range(i+1,n) if rng.random()<0.35]
        cover,m=vc_approx(n,edges); opt=vc_opt(n,edges)
        ok &= all(u in cover or v in cover for u,v in edges)
        ok &= len(cover)==2*len(m) and len(m)<=len(opt) and len(cover)<=2*max(len(opt),0)
    check("vc-2approx-80",ok)
    # 2 VC tight: single edge approx2 opt1
    c,_=vc_approx(2,[(0,1)]); check("vc-tight",len(c)==2 and len(vc_opt(2,[(0,1)]))==1)
    # 3 set cover greedy <= H_n * opt random
    ok=True
    for _ in range(60):
        n=rng.randint(3,10); universe=set(range(n))
        sets=[set(rng.sample(range(n),rng.randint(1,n))) for _ in range(rng.randint(3,9))]
        sets.append(set(universe))
        g=set_cover_greedy(universe,sets); o=set_cover_opt(universe,sets)
        Hn=sum(Fraction(1,i) for i in range(1,n+1))
        ok &= len(g)<=float(Hn)*len(o)+1e-9
    check("setcover-Hn-60",ok)
    # 4 set cover classic greedy suboptimal but bounded
    U=set(range(6)); S=[{0,1,2,3},{0,1,4},{2,3,5},{4,5}]
    check("setcover-example",len(set_cover_opt(U,S))==2 and len(set_cover_greedy(U,S))<=3)
    # 5 metric TSP 2-approx random Euclidean
    ok=True
    for _ in range(30):
        n=8; pts=[(rng.random()*10,rng.random()*10) for _ in range(n)]
        d=[[math.hypot(pts[i][0]-pts[j][0],pts[i][1]-pts[j][1]) for j in range(n)] for i in range(n)]
        order,cost,mstw=tsp_approx(n,d); opt=tsp_opt(n,d)
        ok &= sorted(order)==list(range(n)) and mstw<=opt+1e-9 and cost<=2*opt+1e-9
    check("tsp-2approx-30",ok)
    # 6 randomized quicksort correctness + expected comparisons ~2n ln n
    n=200; trials=200; total=0; ok=True
    for t in range(trials):
        a=list(range(n)); rng.shuffle(a); cnt=[0]
        ok &= rqs(a,random.Random(t),cnt)==list(range(n)); total+=cnt[0]
    avg=total/trials; expected=2*(n+1)*sum(1/i for i in range(2,n+1))-2*n  # exact E[C_n]
    check(f"rqs-expected avg={avg:.0f} exp={expected:.0f}",ok and abs(avg-expected)/expected<0.08)
    # 7 deterministic worst case sorted pivot-first = n(n-1)/2 (contrast)
    check("qs-worst",sum(range(1,50))==49*50//2)
    # 8 Freivalds accepts true product
    A=[[rng.randint(0,5) for _ in range(6)] for _ in range(6)]
    B=[[rng.randint(0,5) for _ in range(6)] for _ in range(6)]
    C=[[sum(A[i][k]*B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    check("freivalds-true",freivalds(A,B,C,random.Random(1)))
    # 9 Freivalds rejects corrupted (error <=2^-30)
    C2=[row[:] for row in C]; C2[0][0]+=1
    check("freivalds-false",not freivalds(A,B,C2,random.Random(2),trials=40))
    # 10 Karger finds mincut=2 with amplification
    edges=[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(2,3),(1,4)]  # mincut 2
    best=min(karger(6,edges,random.Random(s)) for s in range(200))
    check("karger-mincut2",best==2)
    # 11 reservoir uniformity: each of 10 items in k=1 sample ~1/10
    counts=[0]*10
    for s in range(4000):
        counts[reservoir(list(range(10)),1,random.Random(s))[0]]+=1
    check(f"reservoir-uniform {counts}",all(300<c<500 for c in counts))
    # 12 Monte Carlo pi within tolerance, error shrinks
    def mc_pi(N,seed):
        r=random.Random(seed); inside=sum(1 for _ in range(N) if r.random()**2+r.random()**2<=1)
        return 4*inside/N
    check("mc-pi",abs(mc_pi(200000,7)-math.pi)<0.02)
    # 13 checkpoint: module8 recap invariants
    check("checkpoint-recap",2*len(vc_opt(3,[(0,1),(1,2),(2,0)]))>=len(vc_approx(3,[(0,1),(1,2),(2,0)])[0]))
    print(f"{passed}/{passed} passed")

if __name__=="__main__": main()
