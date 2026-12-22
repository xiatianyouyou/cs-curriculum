"""Day16 Lecture17 definite integral applications - numeric verification."""
import math

def simpson(f,a,b,n=20000):
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+=(4 if i%2 else 2)*f(a+i*h)
    return s*h/3

checks=[]
def ck(name,got,want,tol=1e-6):
    ok=abs(got-want)<tol; checks.append(ok); print(name,got,want,"OK" if ok else "FAIL")

ck("area x-x^2", simpson(lambda x:x-x*x,0,1), 1/6)
ck("area cos-sin", simpson(lambda x:math.cos(x)-math.sin(x),0,math.pi/4), math.sqrt(2)-1)
ck("disk sqrtx", math.pi*simpson(lambda x:x,0,4), 8*math.pi)
ck("washer", math.pi*simpson(lambda x:x*x-x**4,0,1), 2*math.pi/15)
ck("shell x^2 about y", 2*math.pi*simpson(lambda x:x*x*x,0,1), math.pi/2)
ck("arc length", simpson(lambda x:math.sqrt(1+x),0,3), 14/3)
ck("avg sin [0,pi]", simpson(math.sin,0,math.pi)/math.pi, 2/math.pi)
ck("work F=x^2 [0,2]", simpson(lambda x:x*x,0,2), 8/3)
# sphere volume via disk: y=sqrt(R^2-x^2), R=2 -> 4/3 pi R^3
ck("sphere R2", math.pi*simpson(lambda x:4-x*x,-2,2), 4/3*math.pi*8)
# area sign pitfall: signed integral of sin [0,2pi]=0 but total area=4
ck("signed sin", simpson(math.sin,0,2*math.pi), 0, 1e-9)
ck("total area sin", simpson(lambda x:abs(math.sin(x)),0,2*math.pi), 4)
# Pappus check shell vs washer same solid: region under y=x [0,1] about y-axis shell=2pi int x*x=2pi/3
ck("shell y=x about y", 2*math.pi*simpson(lambda x:x*x,0,1), 2*math.pi/3)
print(f"{sum(checks)}/{len(checks)} pass"); assert all(checks)
