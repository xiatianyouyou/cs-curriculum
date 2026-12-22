import math
passed=total=0
def check(name,cond):
    global passed,total; total+=1; passed+=bool(cond)
    print(("PASS" if cond else "FAIL"),name)
# f=x^3-3x, f'=3x^2-3 crit +-1, f''=6x inflection 0
f=lambda x:x**3-3*x; fp=lambda x:3*x*x-3; fpp=lambda x:6*x
check("crit -1,1",fp(-1)==0 and fp(1)==0)
check("local max (-1,2)",f(-1)==2 and fp(-2)>0>fp(0))
check("local min (1,-2)",f(1)==-2 and fp(0)<0<fp(2))
check("inflection 0 sign change",fpp(-1)<0<fpp(1) and f(0)==0)
check("odd symmetry",all(abs(f(-x)+f(x))<1e-9 for x in [0.5,1.7,3]))
# g=x*e^-x, g'=(1-x)e^-x max x=1, g''=(x-2)e^-x inflection 2, horiz asymptote 0
g=lambda x:x*math.exp(-x); gp=lambda x:(1-x)*math.exp(-x); gpp=lambda x:(x-2)*math.exp(-x)
check("g max at 1",abs(gp(1))<1e-12 and gp(0)>0>gp(2) and abs(g(1)-1/math.e)<1e-12)
check("g inflection 2",abs(gpp(2))<1e-12 and gpp(1)<0<gpp(3))
check("g asymptote ->0",abs(g(30))<1e-9 and g(-2)<0)
# h=(x^2-1)/(x-2): vertical asymptote x=2, oblique y=x+2
h=lambda x:(x*x-1)/(x-2)
check("oblique asymptote",abs(h(1000)-(1000+2))<0.01)
check("vertical asymptote blowup",h(2.001)>1000 and h(1.999)<-1000)
check("h zeros +-1",h(1)==0 and h(-1)==0)
# numeric derivative matches analytic (central diff)
for x in [-1.5,0.3,2.2]:
    num=(f(x+1e-6)-f(x-1e-6))/2e-6; check(f"f' numeric {x}",abs(num-fp(x))<1e-6)
    num=(g(x+1e-6)-g(x-1e-6))/2e-6; check(f"g' numeric {x}",abs(num-gp(x))<1e-6)
print(f"{passed}/{total}")
