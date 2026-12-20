import math
def approx(f,x,hs): return [(h,f(x+h)) for h in hs]
# sin x / x ->1
for h in [0.1,0.01,0.001]: print(h, math.sin(h)/h)
assert abs(math.sin(1e-6)/1e-6-1)<1e-9
# (x^2-1)/(x-1)->2 removable discontinuity
f=lambda x:(x*x-1)/(x-1)
assert abs(f(1+1e-7)-2)<1e-5
# derivative of sqrt x at 4 =1/4 via limit definition numeric
g=lambda h:(math.sqrt(4+h)-2)/h
assert abs(g(1e-7)-0.25)<1e-6
# continuity: piecewise, left/right limits
left=lambda x:x+1; right=lambda x:3-x
assert left(1)==right(1)==2
# IVT bisection root x^3-x-1 in [1,2]
a,b=1,2; p=lambda x:x**3-x-1
for _ in range(60):
 m=(a+b)/2
 if p(a)*p(m)<=0:b=m
 else:a=m
print('root',m,p(m)); assert abs(p(m))<1e-12
print('all limit checks pass')
