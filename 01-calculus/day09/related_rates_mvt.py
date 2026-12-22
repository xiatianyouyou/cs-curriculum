import math
checks=[]
def ck(name,got,want,tol=1e-9):
    ok=abs(got-want)<tol; checks.append(ok); print(name,got,want,ok)
# numeric derivative helper (central difference) to verify chain-rule rates
def num_d(f,t,h=1e-6): return (f(t+h)-f(t-h))/(2*h)
# 1 balloon r(t): V=100t, r=(75t/pi)^(1/3); at r=5, t=4pi*125/3/100=5pi/3
t0=5*math.pi/3; r=lambda t:(75*t/math.pi)**(1/3)
ck("balloon r=5",r(t0),5); ck("balloon dr/dt=1/pi",num_d(r,t0),1/math.pi,1e-6)
# 2 ladder x=t+3? x=3 at t=0 dx/dt=1, y=sqrt(25-x^2)
y=lambda t: math.sqrt(25-(3+t)**2); ck("ladder dy/dt=-3/4",num_d(y,0),-0.75,1e-6)
# 3 cone h: V=2t=pi h^3/12 -> h=(24t/pi)^(1/3); h=4 at t=8pi/3
t1=8*math.pi/3; h=lambda t:(24*t/math.pi)**(1/3)
ck("cone h=4",h(t1),4); ck("cone dh/dt=1/2pi",num_d(h,t1),1/(2*math.pi),1e-6)
# 4 cars
z=lambda t: math.hypot(3*t,4*t); ck("cars dz/dt=5",num_d(z,2),5,1e-6)
ck("cars formula",(3*2*3+4*2*4)/(5*2),5)
# 5 MVT x^3 [0,2]
c=2/math.sqrt(3); ck("mvt c in interval",1 if 0<c<2 else 0,1); ck("mvt 3c^2=4",3*c*c,4)
# 6 sin MVT + Lipschitz bound |sin b-sin a|<=|b-a|
c2=math.acos(2/math.pi); ck("sin mvt cos c=2/pi",math.cos(c2),2/math.pi)
ck("lipschitz sin",1 if abs(math.sin(1.2)-math.sin(0.3))<=0.9 else 0,1)
# Rolle counterexample |x| on [-1,1]: derivative never 0 where defined
ck("rolle |x| slope", (abs(1)-abs(-1))/2, 0)
print(f"{sum(checks)}/{len(checks)} pass"); assert all(checks)
