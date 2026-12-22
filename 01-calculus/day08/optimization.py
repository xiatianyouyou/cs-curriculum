import math
ok=0; tot=0
def chk(c):
    global ok,tot; tot+=1; ok+=bool(c)
# fence numeric scan
best=max((x*(100-2*x),x) for x in [i/100 for i in range(1,5000)])
chk(abs(best[1]-25)<0.02 and abs(best[0]-1250)<0.01)
# box
best=max((x*(12-2*x)**2,x) for x in [i/1000 for i in range(1,6000)])
chk(abs(best[1]-2)<0.01 and abs(best[0]-128)<0.01)
# closest point derivative zero
for s in (1,-1):
    x=s*math.sqrt(1.5); chk(abs(2*x+4*x*(x*x-2))<1e-9)
chk((1.5+(1.5-2)**2) < (0+4))  # beats vertex
# cylinder h=2r
r=(500/math.pi)**(1/3); chk(abs(math.pi*r*r*2*r-1000)<1e-6)
S=lambda r:2*math.pi*r*r+2000/r
chk(S(r)<S(r*1.01) and S(r)<S(r*0.99))
# approx
lin=2+0.1/4; chk(lin>math.sqrt(4.1)); chk(abs(lin-math.sqrt(4.1))<0.001)
quad=lin-0.1**2/64; chk(abs(quad-math.sqrt(4.1))<abs(lin-math.sqrt(4.1)))
# Newton cubert2
x=1.5
for _ in range(6): x=x-(x**3-2)/(3*x*x)
chk(abs(x-2**(1/3))<1e-12)
# closed interval f=x^3-3x on [-2,3]: crit +-1, endpoints win max 18 at x=3, min -2
vals={x:x**3-3*x for x in (-2,-1,1,3)}
chk(max(vals,key=vals.get)==3 and min(vals.values())==-2)
print(f"{ok}/{tot} pass"); assert ok==tot
