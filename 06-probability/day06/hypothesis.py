import math
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
# H0 mu=5, sample mean 6.2, sigma=2, n=16 => SE=0.5, z=2.4 >1.96 reject at 5%
se=2/math.sqrt(16); z=(6.2-5)/se
ck("SE=0.5", se==0.5); ck("z=2.4", abs(z-2.4)<1e-9); ck("reject 5%", abs(z)>1.96)
# mean 5.4 => z=0.8 fail to reject
z2=(5.4-5)/se; ck("z2=0.8", abs(z2-0.8)<1e-9); ck("fail reject", abs(z2)<=1.96)
# p approx two-sided for z=2.4 ~0.0164 using erf
p=2*(1-0.5*(1+math.erf(abs(z)/math.sqrt(2))))
ck("p~0.016", abs(p-0.0164)<0.001); ck("p<0.05", p<0.05)
# type I alpha=0.05, power concept; larger n smaller SE larger z same effect
se64=2/math.sqrt(64); ck("SE64=0.25", se64==0.25); ck("z grows", (6.2-5)/se64>z)
# proportion H0 p=0.5, phat=0.6 n=100 SE=0.05 z=2 reject
sep=math.sqrt(0.5*0.5/100); ck("prop SE .05", abs(sep-0.05)<1e-9); ck("prop z=2", abs((0.6-0.5)/sep-2)<1e-9)
# emotion mean test: H0=5 mean6.2 same -> reject, mood shifted
ck("emotion reject", abs(z)>1.96)
for n,ok in checks: print(n,"OK" if ok else "FAIL")
print(f"{sum(ok for _,ok in checks)}/{len(checks)} passed")
assert all(ok for _,ok in checks)
