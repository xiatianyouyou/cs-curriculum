"""Day18 Lecture19 series convergence tests. Run: python3 series_convergence.py"""
import math
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
# 1 nth-term
ck("nth-term n/(n+1)->1 diverges", abs(10000/10001-1)<1e-3)
ck("nth-term 1/n^2->0 inconclusive alone", 1/10000**2<1e-7)
# 2 geometric / ratio
ck("geometric sum (1/2)^n n>=1 =1", abs(sum(0.5**n for n in range(1,80))-1)<1e-12)
ck("ratio limit 1/2<1", 0.5<1)
# 3 p-series
h=sum(1/n for n in range(1,10001)); ck("harmonic ~ln N+gamma diverges slowly", abs(h-(math.log(10000)+0.5772156649))<1e-3)
ck("sum 1/n^2 = pi^2/6", abs(sum(1/n**2 for n in range(1,200000))-math.pi**2/6)<1e-5)
# 4 alternating
alt=sum(((-1)**(n+1))/n for n in range(1,20001)); ck("alternating harmonic = ln2", abs(alt-math.log(2))<1e-4)
ck("alternating error <= first dropped", abs(alt-math.log(2))<=1/20001+1e-12)
ck("not absolutely convergent (harmonic part)", h>9)
# 5 ratio with factorial
ck("10^n/n! sum = e^10", abs(sum(10**n/math.factorial(n) for n in range(60))-math.e**10)<1e-6)
ck("n!/10^n terms grow eventually", math.factorial(30)/10**30 > math.factorial(20)/10**20)
# 6 comparison/telescoping
ck("sum 1/(n^2+n)=1 telescoping", abs(sum(1/(n*n+n) for n in range(1,100000))-1)<2e-5)
ck("comparison termwise <=1/n^2", all(1/(n*n+n)<=1/n**2 for n in range(1,100)))
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} pass")
assert all(ok for _,ok in checks)
