"""Module 5 Day 1: vectors - add/scale/dot/norm/projection, matrix-vector.
Emotion vector sync: [joy, calm, sad] counts dotted with weights = score."""
import math
from fractions import Fraction as F

checks = []
def ck(name, cond):
    checks.append((name, bool(cond))); assert cond, name

def add(u, v): return tuple(a + b for a, b in zip(u, v))
def scale(c, u): return tuple(c * a for a in u)
def dot(u, v): return sum(a * b for a, b in zip(u, v))
def norm2(u): return dot(u, u)

u, v = (1, 2, 3), (4, -1, 2)
ck("add", add(u, v) == (5, 1, 5))
ck("scale", scale(3, u) == (3, 6, 9))
ck("dot", dot(u, v) == 4 - 2 + 6)
ck("norm2", norm2((3, 4)) == 25)
ck("orthogonal dot=0", dot((1, 1), (1, -1)) == 0)
ck("pythagoras orth", norm2(add((1, 1), (1, -1))) == norm2((1, 1)) + norm2((1, -1)))
# projection of u onto v: coeff = (u.v)/(v.v)
coeff = F(dot(u, v), norm2(v))
ck("proj coeff", coeff == F(8, 21))
proj = tuple(coeff * a for a in v)
ck("residual orthogonal to v", dot(tuple(a - b for a, b in zip(u, proj)), v) == 0)
# linear combination / span: (5,1,5) = u+v already; 2u-v
ck("lin combo", add(scale(2, u), scale(-1, v)) == (-2, 5, 4))
# matrix-vector = combination of columns: A=[[1,2],[3,4]], x=(5,6)
A = ((1, 2), (3, 4)); x = (5, 6)
Ax = tuple(dot(row, x) for row in A)
ck("matvec rows", Ax == (17, 39))
ck("matvec = col combo", Ax == add(scale(5, (1, 3)), scale(6, (2, 4))))
# emotion vector: counts [joy=3, calm=1, sad=1] . weights [2,1,-2] = 5
ck("emotion score dot", dot((3, 1, 1), (2, 1, -2)) == 5)
ck("cosine identical=1", abs(dot(u, u) / norm2(u) - 1) < 1e-12)
ck("unit vector norm", abs(math.sqrt(norm2(scale(F(1, 5), (3, 4)))) - 1) < 1e-12)

print(f"{sum(c for _, c in checks)}/{len(checks)} checks passed")
