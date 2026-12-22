"""Module 5 day14: PCA intro. Pure python, self-checking.
PCA = center data, eigendecompose covariance (symmetric PSD),
project onto top eigenvectors; explained variance = lambda / sum(lambda).
Equivalently SVD of centered data: scores = U*Sigma, PCs = rows of V^T.
"""
import math

def close(a, b, tol=1e-9): return abs(a - b) < tol
def dot(u, v): return sum(a * b for a, b in zip(u, v))
def norm(u): return math.sqrt(dot(u, u))

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)

# Covariance C=[[5,2],[2,2]]: trace 7, det 6 -> eigenvalues 6 and 1
C = [[5.0, 2.0], [2.0, 2.0]]
lam1, lam2 = 6.0, 1.0
pc1 = [2 / math.sqrt(5), 1 / math.sqrt(5)]    # C v = 6v
pc2 = [-1 / math.sqrt(5), 2 / math.sqrt(5)]   # C v = 1v
def matvec(M, v): return [dot(row, v) for row in M]
check("eigenpair1 C*pc1=6*pc1", all(close(a, 6 * b) for a, b in zip(matvec(C, pc1), pc1)))
check("eigenpair2 C*pc2=1*pc2", all(close(a, 1 * b) for a, b in zip(matvec(C, pc2), pc2)))
check("pcs orthonormal", close(norm(pc1), 1) and close(norm(pc2), 1) and close(dot(pc1, pc2), 0))
check("explained variance pc1 = 6/7 ~85.7%", close(lam1 / (lam1 + lam2), 6 / 7))

# Build centered data with exactly this covariance (divide by n):
# scores s (var 6) along pc1, t (var 1) along pc2, s.t = 0
s = [math.sqrt(12), -math.sqrt(12), 0.0, 0.0]
t = [0.0, 0.0, math.sqrt(2), -math.sqrt(2)]
X = [[si * pc1[0] + ti * pc2[0], si * pc1[1] + ti * pc2[1]] for si, ti in zip(s, t)]
n = len(X)
mean = [sum(r[j] for r in X) / n for j in range(2)]
check("data already centered", all(close(m, 0) for m in mean))
cov = [[sum(r[i] * r[j] for r in X) / n for j in range(2)] for i in range(2)]
check("sample covariance = C", all(close(cov[i][j], C[i][j]) for i in range(2) for j in range(2)))

scores1 = [dot(r, pc1) for r in X]
check("pc1 scores recover s", all(close(a, b) for a, b in zip(scores1, s)))
var1 = sum(v * v for v in scores1) / n
check("variance along pc1 = lambda1 = 6", close(var1, 6.0))

# Rank-1 reconstruction: keep pc1 only, mean squared error = lambda2 = 1
recon = [[sc * pc1[0], sc * pc1[1]] for sc in scores1]
mse = sum((X[i][j] - recon[i][j]) ** 2 for i in range(n) for j in range(2)) / n
check("rank-1 recon MSE = discarded lambda2 = 1", close(mse, 1.0))

# Centering matters: shift data, PCA must subtract mean first
shift = [10.0, -3.0]
Xs = [[r[0] + shift[0], r[1] + shift[1]] for r in X]
ms = [sum(r[j] for r in Xs) / n for j in range(2)]
Xc = [[r[0] - ms[0], r[1] - ms[1]] for r in Xs]
check("centering shifted data recovers X",
      all(close(Xc[i][j], X[i][j]) for i in range(n) for j in range(2)))

# Scaling warning: multiply feature0 by 10 -> pc1 swings toward feature0
Cscaled = [[500.0, 20.0], [20.0, 2.0]]
# top eigenvector of [[500,20],[20,2]] is almost (1, small)
tr, det = 502.0, 500 * 2 - 400
lam_big = (tr + math.sqrt(tr * tr - 4 * det)) / 2
v = [20.0, lam_big - 500.0]; v = [x / norm(v) for x in v]
check("scaling x10 makes pc1 ~ feature0 axis", v[0] > 0.999)

# Emotion sync (Xiaoyou HCI track): valence/arousal strongly correlated,
# pc1 = overall emotional intensity axis, explains most variance.
Ce = [[4.0, 1.8], [1.8, 1.0]]  # var(valence)=4, var(arousal)=1, cov=1.8
tr, det = 5.0, 4.0 - 3.24
l1 = (tr + math.sqrt(tr * tr - 4 * det)) / 2
check("emotion pc1 explains >95% variance", l1 / tr > 0.95)
print(f"emotion lambda1={l1:.4f} explained={l1/tr:.1%}")

# Total variance preserved: sum lambda = trace = sum feature variances
check("sum lambda = trace(C) = 7", close(lam1 + lam2, C[0][0] + C[1][1]))

passed = sum(1 for _, ok in checks if ok)
print(f"{passed}/{len(checks)} checks passed")
assert passed == len(checks)
