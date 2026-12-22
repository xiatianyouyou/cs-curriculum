from fractions import Fraction as F
import math
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
# Geometric p=1/6 (first success trial): P(X=k)=(5/6)^(k-1)/6, E=6, Var=30
ck("geom P(X=1)",F(1,6)==F(1,6)); ck("geom P(X=2)",F(5,36)==F(5,6)*F(1,6))
ck("geom E=1/p",F(1,1)/F(1,6)==6); ck("geom Var=(1-p)/p^2",F(5,6)/F(1,36)==30)
ck("geom CDF P(X<=2)",1-F(5,6)**2==F(11,36))
# Poisson lambda=2: P(X=0)=e^-2, E=Var=2
ck("poisson P0",abs(math.exp(-2)-0.1353352832)<1e-9)
ck("poisson P2",abs(math.exp(-2)*2-0.2706705665)<1e-9)  # e^-2*2^2/2!
# Uniform(0,10): E=5 Var=100/12, P(2<X<5)=0.3
ck("uniform E/Var/P", (0+10)/2==5 and abs(100/12-8.3333)<1e-3 and (5-2)/10==0.3)
# Exponential rate=1/3 (mean3): P(X>3)=e^-1, memoryless P(X>6|X>3)=e^-1
ck("exp survival",abs(math.exp(-1)-0.3678794412)<1e-9)
ck("exp memoryless",abs(math.exp(-2)/math.exp(-1)-math.exp(-1))<1e-12)
# Normal: P(|Z|<1)~0.6827, P(|Z|<2)~0.9545 via erf
phi=lambda z:0.5*(1+math.erf(z/math.sqrt(2)))
ck("normal 68",abs(phi(1)-phi(-1)-0.6826894921)<1e-9)
ck("normal 95",abs(phi(2)-phi(-2)-0.9544997361)<1e-9)
# Binomial CDF n=10 p=1/2 P(X<=2)=(1+10+45)/1024
ck("binom CDF",sum(math.comb(10,k) for k in range(3))==56)
# HCI sync: emotion score ~ Normal(mean5, sd2): P(score>7)=P(Z>1)~0.1587
ck("HCI P(emotion>7)",abs((1-phi(1))-0.1586552539)<1e-9)
for n,ok in checks: print(("PASS" if ok else "FAIL"),n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}")
assert all(ok for _,ok in checks)
