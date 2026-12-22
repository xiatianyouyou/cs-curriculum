import math
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
# dy/dx = ky, y(0)=3,k=0.5 => y=3e^{0.5x}; verify derivative numeric
y=lambda x:3*math.exp(0.5*x)
ck("exp growth value", abs(y(2)-3*math.e)<1e-9)
ck("exp growth ODE", abs((y(1.001)-y(0.999))/0.002-0.5*y(1))<1e-3)
# dy/dx = x/y, y(0)=2 => y=sqrt(x^2+4)
y2=lambda x:math.sqrt(x*x+4)
ck("x/y value", abs(y2(3)-math.sqrt(13))<1e-12)
ck("x/y ODE", abs((y2(3.001)-y2(2.999))/0.002-3/y2(3))<1e-3)
# cooling: dT/dt=-k(T-20), T0=100,k=0.1 => T=20+80e^{-0.1t}
T=lambda t:20+80*math.exp(-0.1*t)
ck("cooling t0", T(0)==100)
ck("cooling limit", abs(T(200)-20)<1e-6)
ck("cooling half excess", abs(T(math.log(2)/0.1)-60)<1e-9)
# logistic dy/dt=r y(1-y/K), r=1,K=10,y0=1 => y=10/(1+9e^-t)
L=lambda t:10/(1+9*math.exp(-t))
ck("logistic y0", abs(L(0)-1)<1e-12)
ck("logistic limit K", abs(L(50)-10)<1e-6)
ck("logistic ODE", abs((L(2.001)-L(1.999))/0.002-L(2)*(1-L(2)/10))<1e-3)
# dy/dx=2x cos? separable dy=... y'= (1+x)/(?) simple: y'=x^2, y0=1 => x^3/3+1
ck("poly", abs((27/3+1)-10)<1e-12)
# equilibrium: y'=y(1-y) equilibria 0,1 stability sign
f=lambda y:y*(1-y)
ck("equilibria", f(0)==0 and f(1)==0 and f(0.5)>0 and f(2)<0)
for n,c in checks: print(n,"OK" if c else "FAIL")
print(f"{sum(c for _,c in checks)}/{len(checks)} passed")
assert all(c for _,c in checks)
