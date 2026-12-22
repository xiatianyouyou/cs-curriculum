import math
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return math.sqrt(dot(a,a))
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
# A = [[1,2],[2,4]] rank1; row space span(1,2), null space span(2,-1)?? A x=0: x+2y=0 => (2,-1)
ck("row dot null =0", dot((1,2),(2,-1))==0)
ck("col dot left-null=0", dot((1,2),(2,-1))==0)  # A^T y=0 same here symmetric
ck("dim row+null=n", 1+1==2)
ck("dim col+leftnull=m", 1+1==2)
ck("orthogonal 3-4", dot((3,0),(0,4))==0)
ck("norm 3-4-5", norm((3,4))==5)
# projection of b=(2,2) onto a=(1,0): (2,0); onto (1,1): ((4)/2)*(1,1)=(2,2)
def proj(b,a):
    c=dot(b,a)/dot(a,a); return tuple(c*x for x in a)
ck("proj onto x-axis", proj((2,2),(1,0))==(2.0,0.0))
ck("proj onto diag", proj((2,2),(1,1))==(2.0,2.0))
ck("residual perp", dot((0,2),(1,0))==0)
# emotion: joy/calm orthogonal axes, mixed (3,4) norm5, proj joy=3 calm=4
ck("emotion norm", norm((3,4))==5)
ck("emotion proj joy", proj((3,4),(1,0))==(3.0,0.0))
ck("pythagoras", norm((3,4))**2==3**2+4**2)
for n,ok in checks: print(n, "OK" if ok else "FAIL")
print(f"{sum(ok for _,ok in checks)}/{len(checks)} passed")
assert all(ok for _,ok in checks)
