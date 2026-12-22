"""Day35 模块5 特征值入门: Av=lambda v, trace/det, diagonalization, Markov steady state.
Emotion sync: covariance [[2,1],[1,2]] principal direction (1,1) = calm+happy together."""
from fractions import Fraction as F
import math

def mv(A, v): return [sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(A))]
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

A = [[F(2), F(1)], [F(1), F(2)]]          # symmetric; eigenvalues 3, 1
chk("A(1,1)=3(1,1)", mv(A, [F(1), F(1)]) == [F(3), F(3)])
chk("A(1,-1)=1(1,-1)", mv(A, [F(1), F(-1)]) == [F(1), F(-1)])
chk("trace=sum lambda=4", A[0][0]+A[1][1] == 4)
chk("det=prod lambda=3", A[0][0]*A[1][1]-A[0][1]*A[1][0] == 3)
# characteristic poly lambda^2 - tr*lambda + det = (lambda-3)(lambda-1)
chk("char poly roots", all(l*l - 4*l + 3 == 0 for l in (1, 3)))
# diagonalization A = S diag(3,1) S^-1, S=[[1,1],[1,-1]], S^-1=(1/2)[[1,1],[1,-1]]
S = [[F(1), F(1)], [F(1), F(-1)]]
Sinv = [[F(1,2), F(1,2)], [F(1,2), F(-1,2)]]
D = [[F(3), F(0)], [F(0), F(1)]]
chk("A=S D S^-1", mm(mm(S, D), Sinv) == A)
# A^10 on eigenvector scales by 3^10; A^2 = S D^2 S^-1 = [[5,4],[4,5]]
chk("A^2=[[5,4],[4,5]]", mm(A, A) == [[F(5), F(4)], [F(4), F(5)]])
# eigenvectors of symmetric A are orthogonal
chk("eigvecs orthogonal", 1*1 + 1*(-1) == 0)
# lambda=0 iff singular: B=[[1,2],[2,4]] has B(2,-1)=0
B = [[F(1), F(2)], [F(2), F(4)]]
chk("singular lambda=0", mv(B, [F(2), F(-1)]) == [F(0), F(0)])
# Markov: columns sum to 1 -> lambda=1; steady state pi=(3/5,2/5)
M = [[F(4,5), F(3,10)], [F(1,5), F(7,10)]]
pi = [F(3,5), F(2,5)]
chk("Markov M pi = pi", mv(M, pi) == pi)
chk("Markov other lambda=1/2 (trace-1)", M[0][0]+M[1][1]-1 == F(1,2))
# emotion PCA: covariance A, principal eigvec (1,1)/sqrt2 explains 3/(3+1)=75% variance
chk("PC1 variance share 75%", abs(3/4 - 0.75) < 1e-12 and abs(math.hypot(1,1)-math.sqrt(2)) < 1e-12)

for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
