import random, math
random.seed(51); checks=[]
def ck(name,cond,info=""): checks.append((name,cond,info)); print(("PASS" if cond else "FAIL"),name,info)
# chaining hash table, load factor alpha=n/m, expected probes ~1+alpha/2 success
m=1000; n=700; table=[[] for _ in range(m)]
keys=[random.randrange(10**9) for _ in range(n)]
for k in keys: table[k % m].append(k)
probes=[]
for k in keys:
    b=table[k%m]; probes.append(b.index(k)+1)
avg=sum(probes)/len(probes); alpha=n/m
ck("chaining avg probes near 1+alpha/2", abs(avg-(1+alpha/2))<0.15, f"avg={avg:.3f} pred={1+alpha/2:.3f} alpha={alpha}")
ck("max chain bounded", max(len(b) for b in table)<=8, f"max={max(len(b) for b in table)}")
ck("empty buckets ~ m*e^-alpha", abs(sum(1 for b in table if not b)-m*math.exp(-alpha))<60, f"empty={sum(1 for b in table if not b)} pred={m*math.exp(-alpha):.0f}")
# universal hashing: h_a(x)=((a x) mod p) mod m collision prob <=1/m approx
p=1000003; trials=20000; coll=0
x,y=12345,67890
for _ in range(trials):
    a=random.randrange(1,p)
    if ((a*x)%p)%m==((a*y)%p)%m: coll+=1
ck("universal collision ~1/m", coll/trials < 2/m, f"rate={coll/trials:.5f} 1/m={1/m}")
# open addressing linear probing clustering vs chaining at alpha .7
m2=1000; t=[None]*m2; pr=[]
for k in keys:
    i=k%m2; c=1
    while t[i] is not None: i=(i+1)%m2; c+=1
    t[i]=k; pr.append(c)
ck("linear probing insert probes > chaining", sum(pr)/len(pr)>avg, f"lp={sum(pr)/len(pr):.3f} chain={avg:.3f}")
# dynamic array amortized: doubling total copies <2n
for N in (100,1000,10000):
    cap=1; size=0; copies=0
    for _ in range(N):
        if size==cap: copies+=size; cap*=2
        size+=1
    ck(f"doubling copies<2N N={N}", copies<2*N, f"copies={copies}")
# accounting: charge 3 per append covers copy; potential Phi=2*size-cap
cap=1;size=0;ok=True
for _ in range(500):
    phi_before=2*size-cap
    actual=1
    if size==cap: actual+=size; cap*=2
    size+=1; phi_after=2*size-cap
    if actual+(phi_after-phi_before)>3: ok=False
ck("potential method amortized <=3", ok)
# binary counter amortized flips <=2n
bits=[0]*20; flips=0; N=1000
for _ in range(N):
    i=0
    while bits[i]==1: bits[i]=0; flips+=1; i+=1
    bits[i]=1; flips+=1
ck("binary counter flips<=2N", flips<=2*N, f"flips={flips}")
ck("binary counter value", sum(b<<i for i,b in enumerate(bits))==N)
# multipop stack amortized
stack=[]; ops=0
for i in range(100): stack.append(i); ops+=1
for _ in range(10):
    for _ in range(min(10,len(stack))): stack.pop(); ops+=1
ck("multipop total O(n)", ops<=200 and not stack, f"ops={ops}")
print(f"{sum(c for _,c,_ in checks)}/{len(checks)} passed")
assert all(c for _,c,_ in checks)
