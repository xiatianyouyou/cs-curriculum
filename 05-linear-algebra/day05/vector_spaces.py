"""Day30 Module5: vector spaces, subspaces, span, column/null space. Exact checks."""
from fractions import Fraction as F

def add(u, v): return tuple(a + b for a, b in zip(u, v))
def scale(c, u): return tuple(c * a for a in u)
def matvec(A, x): return tuple(sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A)))

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

# Subspace: plane x+y+z=0 in R3
in_plane = lambda v: sum(v) == 0
u, v = (1, -1, 0), (2, 0, -2)
chk("zero in plane", in_plane((0, 0, 0)))
chk("closed under addition", in_plane(add(u, v)))
chk("closed under scaling", in_plane(scale(-3, u)))
# Shifted plane x+y+z=1 is NOT a subspace (no zero vector)
chk("shifted plane lacks zero", sum((0, 0, 0)) != 1)
# Line through origin is a subspace; span of one nonzero vector
chk("span line closed", scale(5, (1, 2)) == (5, 10) and add((1, 2), (2, 4)) == (3, 6))
# Span of (1,0),(0,1) = R2: any (a,b) = a*e1+b*e2
chk("span e1 e2 = R2", add(scale(3, (1, 0)), scale(-2, (0, 1))) == (3, -2))
# Dependent vectors span only a line: (2,4)=2*(1,2)
chk("dependent span is line", scale(2, (1, 2)) == (2, 4))

# Column space: A columns (1,2),(3,4); b=(5,6) = -1*col1+2*col2 ?
A = ((F(1), F(3)), (F(2), F(4)))
chk("b in column space", matvec(A, (F(-1), F(2))) == (F(5), F(6)))
# Singular A2 columns (1,2),(2,4): column space = line y=2x; (1,3) not in it
A2 = ((F(1), F(2)), (F(2), F(4)))
chk("singular col space is line", matvec(A2, (F(3), F(0))) == (F(3), F(6)) and 3 != 2 * 1)

# Nullspace of A2: basis (-2,1); A2 x = 0, dimension = n - rank = 2-1 = 1
chk("nullspace basis vector", matvec(A2, (F(-2), F(1))) == (F(0), F(0)))
chk("nullspace closed under scaling", matvec(A2, scale(F(7), (F(-2), F(1)))) == (F(0), F(0)))
# Emotion sync: weights w=(2,1,-2); score-zero count vectors form nullspace of w^T:
# counts (1,0,1): 2-2=0 -> neutral; (3,1,? ) 6+1-2c=0 has no integer c, use (1,2,2):2+2-4=0
chk("emotion neutral counts in nullspace", 2*1 + 1*0 - 2*1 == 0 and 2*1 + 1*2 - 2*2 == 0)

for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
