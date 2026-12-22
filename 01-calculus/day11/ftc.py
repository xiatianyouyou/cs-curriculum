import math
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
def num_int(f,a,b,n=200000):
    h=(b-a)/n; return h*sum(f(a+(i+0.5)*h) for i in range(n))
def deriv(F,x,h=1e-6): return (F(x+h)-F(x-h))/(2*h)
# FTC1 numeric: F(x)=int_0^x t^2, F'(1.5)=2.25 ; F(x)=int_0^x e^t, F'=e^x
ck("FTC1 x^2", abs(deriv(lambda x: num_int(lambda t:t*t,0,x,20000),1.5)-2.25)<1e-4)
ck("FTC1 exp", abs(deriv(lambda x: num_int(math.exp,0,x,20000),0.7)-math.exp(0.7))<1e-4)
# FTC2 exact vs numeric
ck("int1^2 x^2=7/3", abs(num_int(lambda x:x*x,1,2)-7/3)<1e-9)
ck("int0^pi sin=2", abs(num_int(math.sin,0,math.pi)-2)<1e-9)
ck("int1^e 1/x=1", abs(num_int(lambda x:1/x,1,math.e)-1)<1e-9)
ck("int0^1 e^x=e-1", abs(num_int(math.exp,0,1)-(math.e-1))<1e-9)
ck("int0^1 dx/(1+x^2)=pi/4", abs(num_int(lambda x:1/(1+x*x),0,1)-math.pi/4)<1e-9)
# variable limits
ck("d/dx int_0^{x^2} sin t", abs(deriv(lambda x: num_int(math.sin,0,x*x,20000),1.1)-math.sin(1.21)*2.2)<1e-4)
ck("d/dx int_x^{2x} t =3x", abs(deriv(lambda x: num_int(lambda t:t,x,2*x,20000),1.3)-3.9)<1e-4)
# average value / integral MVT
ck("avg x^2 [0,3]=3 c=sqrt3", abs(num_int(lambda x:x*x,0,3)/3-3)<1e-9 and abs(math.sqrt(3)**2-3)<1e-12)
# antiderivative derivative table spot checks
ck("d arctan = 1/(1+x^2)", abs(deriv(math.atan,0.8)-1/(1+0.64))<1e-6)
ck("d -cos = sin", abs(deriv(lambda x:-math.cos(x),0.9)-math.sin(0.9))<1e-6)
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(o for _,o in checks)}/{len(checks)} pass")
assert all(o for _,o in checks)
