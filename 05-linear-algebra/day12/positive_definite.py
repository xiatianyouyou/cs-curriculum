"""Day37 Module5 day12: positive definite matrices & Cholesky.
A symmetric is PD iff x^T A x > 0 for x != 0 iff eigenvalues > 0
iff leading principal minors > 0 iff pivots > 0 iff A = L L^T.
Emotion link: PD energy = every mood direction costs something;
a zero eigenvalue is a free direction (calm+happy cancel)."""
import math

def qform(A, x):
    return sum(x[i] * A[i][j] * x[j] for i in range(len(x)) for j in range(len(x)))

def eig2(A):
    tr, det = A[0][0] + A[1][1], A[0][0] * A[1][1] - A[0][1] * A[1][0]
    d = math.sqrt(tr * tr - 4 * det)
    return (tr + d) / 2, (tr - d) / 2

def cholesky2(A):
    l11 = math.sqrt(A[0][0]); l21 = A[1][0] / l11
    l22 = math.sqrt(A[1][1] - l21 * l21)
    return [[l11, 0.0], [l21, l22]]

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]

def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]

checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)

A = [[4.0, 2.0], [2.0, 3.0]]          # PD example
B = [[1.0, 2.0], [2.0, 1.0]]          # indefinite
C = [[1.0, 1.0], [1.0, 1.0]]          # PSD singular

la = eig2(A)
chk("A eigenvalues both > 0", la[0] > 0 and la[1] > 0)
chk("A leading minors 4>0, det=8>0 (Sylvester)", A[0][0] == 4 and abs(A[0][0]*A[1][1]-A[0][1]**2 - 8) < 1e-9)
chk("A pivots 4 and 2 > 0", abs((3 - 2*2/4) - 2) < 1e-9)
chk("x^T A x > 0 on samples", all(qform(A, x) > 0 for x in [(1,0),(0,1),(1,1),(1,-1),(2,-3)]))
chk("qform A (1,1) = 11", abs(qform(A, (1,1)) - 11) < 1e-9)
L = cholesky2(A)
chk("Cholesky L = [[2,0],[1,sqrt2]]", abs(L[0][0]-2)<1e-9 and abs(L[1][0]-1)<1e-9 and abs(L[1][1]-math.sqrt(2))<1e-9)
chk("L L^T = A", all(abs(matmul(L, transpose(L))[i][j] - A[i][j]) < 1e-9 for i in range(2) for j in range(2)))
# energy = ||L^T x||^2
x = (1.0, -1.0); y = [sum(transpose(L)[i][j]*x[j] for j in range(2)) for i in range(2)]
chk("x^T A x = ||L^T x||^2 = 3", abs(qform(A, x) - sum(v*v for v in y)) < 1e-9 and abs(qform(A, x)-3) < 1e-9)
# solve Ax=b via Cholesky: b=(6,5) -> x=(1,1)
chk("A (1,1) = (6,5) so Cholesky solve target x=(1,1)",
    abs(A[0][0]+A[0][1]-6)<1e-9 and abs(A[1][0]+A[1][1]-5)<1e-9)
lb = eig2(B)
chk("B indefinite: eigenvalues 3 and -1", abs(lb[0]-3)<1e-9 and abs(lb[1]+1)<1e-9)
chk("B qform (1,-1) = -2 < 0", abs(qform(B, (1,-1)) + 2) < 1e-9)
lc = eig2(C)
chk("C PSD singular: eigenvalues 2,0 and qform (1,-1)=0",
    abs(lc[0]-2)<1e-9 and abs(lc[1])<1e-9 and abs(qform(C,(1,-1)))<1e-9)
chk("det A = product eigenvalues = 8", abs(la[0]*la[1]-8)<1e-9)

print(f"{sum(c for _,c in checks)}/{len(checks)} passed; A eigenvalues={la}")
assert all(c for _, c in checks)
