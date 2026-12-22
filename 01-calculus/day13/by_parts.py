import math
passed=0; total=0
def check(name,cond):
    global passed,total; total+=1; passed+=bool(cond); print(("PASS" if cond else "FAIL"),name)
def deriv(F,x,h=1e-6): return (F(x+h)-F(x-h))/(2*h)
# antiderivative derivative checks at sample points
cases=[
 ("int x e^x", lambda x:(x-1)*math.exp(x), lambda x:x*math.exp(x)),
 ("int x sinx", lambda x:-x*math.cos(x)+math.sin(x), lambda x:x*math.sin(x)),
 ("int lnx", lambda x:x*math.log(x)-x, lambda x:math.log(x)),
 ("int x^2 e^x", lambda x:math.exp(x)*(x*x-2*x+2), lambda x:x*x*math.exp(x)),
 ("int e^x sinx", lambda x:math.exp(x)*(math.sin(x)-math.cos(x))/2, lambda x:math.exp(x)*math.sin(x)),
 ("int x cosx", lambda x:x*math.sin(x)+math.cos(x), lambda x:x*math.cos(x)),
 ("int arctanx", lambda x:x*math.atan(x)-0.5*math.log(1+x*x), lambda x:math.atan(x)),
 ("partial frac", lambda x:0.5*math.log(abs((x-1)/(x+1))), lambda x:1/(x*x-1)),
]
for name,F,f in cases:
    check(name, all(abs(deriv(F,x)-f(x))<1e-5 for x in (0.4,1.3,2.1)))
check("def int0^1 x e^x =1", abs((0*math.exp(1)) - (-1*math.exp(0)) - 1) < 1e-9)  # F(1)-F(0)=0-(-1)
F=lambda x:-x*math.cos(x)+math.sin(x)
check("def int0^pi x sinx = pi", abs(F(math.pi)-F(0)-math.pi)<1e-9)
# numeric Simpson cross-check cyclic case
def simpson(f,a,b,n=2000):
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+= (4 if i%2 else 2)*f(a+i*h)
    return s*h/3
check("simpson e^x sinx 0..1", abs(simpson(lambda x:math.exp(x)*math.sin(x),0,1) - (math.exp(1)*(math.sin(1)-math.cos(1))/2 - (-0.5)))<1e-6)
check("LIATE order sanity", "Log Inverse Algebraic Trig Exponential".split()[0]=="Log")
print(f"{passed}/{total}")
assert passed==total
