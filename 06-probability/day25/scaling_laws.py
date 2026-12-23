import math, random
random.seed(51); checks=[]
def ck(name,cond,info=""): checks.append((name,cond)); print(("PASS" if cond else "FAIL"),name,info)
# Chinchilla: L(N,D)=E + A/N^alpha + B/D^beta, alpha~0.34 beta~0.28; compute-optimal D~20N
E,A,al,B,be=1.69,406.4,0.34,410.7,0.28
def L(N,D): return E+A/N**al+B/D**be
ck("loss decreases with N", L(1e9,2e10)>L(1e10,2e11))
ck("loss decreases with D", L(1e9,2e10)>L(1e9,2e11))
# fixed compute C=6ND, sweep N find optimum ratio D/N near 20
C=6e19; best=None
for logN in [x/20 for x in range(140,220)]:
    N=10**logN; D=C/(6*N); l=L(N,D)
    if best is None or l<best[0]: best=(l,N,D)
ck("compute-optimal D/N in 5..60", 5<best[2]/best[1]<60, f"D/N={best[2]/best[1]:.1f} N={best[1]:.2e}")
# Kaplan: L ~ N^-0.076 power law fit recovery
Ns=[10**x for x in range(6,12)]; Ls=[5*(N/1e6)**-0.076 for N in Ns]
slope=(math.log(Ls[-1])-math.log(Ls[0]))/(math.log(Ns[-1])-math.log(Ns[0]))
ck("power-law exponent recovered", abs(slope+0.076)<1e-9, f"slope={slope:.4f}")
# doubling compute reduces excess loss by 2^-alpha-ish (diminishing returns)
r=(L(2e9,4e10)-E)/(L(1e9,2e10)-E)
ck("diminishing returns ratio in (0.7,0.9)", 0.7<r<0.9, f"ratio={r:.3f}")
# emergence toy: exact-match of k-step task = p^k, sharp in scale via p sigmoid
def exact(scale,k=10):
    p=1/(1+math.exp(-(math.log10(scale)-9)*2)); return p**k
ck("emergence sharpness", exact(1e8)<0.01 and exact(1e11)>0.8, f"{exact(1e8):.4f}->{exact(1e11):.3f}")
ck("per-token smooth while exact sharp", abs((1/(1+math.exp(-2)))-(1/(1+math.exp(2))))<0.8)
# data repetition: 4 epochs ~ fresh, 16 epochs diminishing (muennighoff approx R*~15)
def eff_tokens(D,epochs,R=15): return D*(1+R*(1-math.exp(-(epochs-1)/R)))  # epoch1 fresh, repeats decay
ck("repetition diminishing", eff_tokens(1,12)-eff_tokens(1,8) < eff_tokens(1,8)-eff_tokens(1,4))
# inference cost vs training: total = 6ND + 2N*T, serving dominates at large T
N,D=7e9,1.4e11; train=6*N*D
ck("serving dominates at 1e13 tokens", 2*N*1e13>train, f"train={train:.2e}")
ck("chinchilla 70B tokens ~1.4T? D/N=20 gives 1.4e12", abs(20*70e9-1.4e12)<1)
# overtrain small model for inference (Llama style): smaller N more D wins total cost
def total(N,D,T): return 6*N*D+2*N*T
ck("overtrained small wins at high T", total(7e9,2e12,1e13)<total(7e10,1.4e12,1e13))
print(f"{sum(c for _,c in checks)}/{len(checks)} passed")
assert all(c for _,c in checks)
