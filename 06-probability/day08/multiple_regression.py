"""Day34 模块6 多元回归/残差诊断入门.
y ~ b0 + b1*x1 + b2*x2 solved exactly via normal equations (Fractions)."""
from fractions import Fraction as F

def solve(M, v):
    n = len(v)
    aug = [row[:] + [v[i]] for i, row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if aug[r][c] != 0)
        aug[c], aug[p] = aug[p], aug[c]
        aug[c] = [x / aug[c][c] for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0:
                aug[r] = [a - aug[r][c] * b for a, b in zip(aug[r], aug[c])]
    return [aug[i][n] for i in range(n)]

def fit(X, y):
    # X rows already include intercept column
    p = len(X[0])
    XtX = [[sum(X[k][i] * X[k][j] for k in range(len(X))) for j in range(p)]
           for i in range(p)]
    Xty = [sum(X[k][i] * y[k] for k in range(len(X))) for i in range(p)]
    beta = solve(XtX, Xty)
    fitted = [sum(beta[j] * X[k][j] for j in range(p)) for k in range(len(X))]
    resid = [y[k] - fitted[k] for k in range(len(y))]
    return beta, fitted, resid

# true model y = 1 + 2*x1 - x2 plus small noise on last point
data = [(0, 0, 1), (1, 0, 3), (0, 1, 0), (1, 1, 2), (2, 1, 4), (2, 0, 6)]
X = [[F(1), F(a), F(b)] for a, b, _ in data]
y = [F(c) for _, _, c in data]
beta, fitted, resid = fit(X, y)
ybar = sum(y) / len(y)
sst = sum((v - ybar) ** 2 for v in y)
sse = sum(r * r for r in resid)
r2 = 1 - sse / sst

checks = []
checks.append(("beta recovered near (1,2,-1)",
               abs(beta[1] - 2) < F(1, 2) and abs(beta[2] + 1) < F(1, 2)))
checks.append(("residuals sum to 0 (intercept present)", sum(resid) == 0))
checks.append(("residuals orthogonal to x1 column",
               sum(resid[k] * X[k][1] for k in range(len(y))) == 0))
checks.append(("residuals orthogonal to x2 column",
               sum(resid[k] * X[k][2] for k in range(len(y))) == 0))
checks.append(("R2 in (0.9, 1]", F(9, 10) < r2 <= 1))
checks.append(("SSE < SST", sse < sst))
# exact-fit case: no noise -> beta exact, SSE 0, R2 1
data2 = [(a, b, 1 + 2 * a - b) for a, b, _ in data]
beta2, _, resid2 = fit([[F(1), F(a), F(b)] for a, b, _ in data2],
                       [F(c) for _, _, c in data2])
checks.append(("noiseless beta exact", beta2 == [F(1), F(2), F(-1)]))
checks.append(("noiseless SSE=0", sum(r * r for r in resid2) == 0))
# dropping x2 (simple regression) fits worse: SSE larger
_, _, resid_simple = fit([[F(1), F(a)] for a, _, _ in data], y)
checks.append(("adding real predictor lowers SSE",
               sse < sum(r * r for r in resid_simple)))
# residual diagnostics: one big outlier dominates SSE share
data3 = [(0, 1), (1, 3), (2, 5), (3, 7), (4, 20)]
_, _, r3 = fit([[F(1), F(a)] for a, _ in data3], [F(c) for _, c in data3])
sse3 = sum(r * r for r in r3)
checks.append(("outlier residual is largest", abs(r3[-1]) == max(abs(r) for r in r3)))
checks.append(("outlier share of SSE > 1/3", r3[-1] ** 2 > sse3 / 3))
# emotion sync: joy ~ calm + sleep, constructed positive effects
emo = [(1, 1, 3), (2, 1, 4), (1, 2, 5), (3, 2, 7), (2, 3, 7), (3, 3, 9)]
beta_e, _, _ = fit([[F(1), F(a), F(b)] for a, b, _ in emo],
                   [F(c) for _, _, c in emo])
checks.append(("joy rises with calm and sleep", beta_e[1] > 0 and beta_e[2] > 0))

print("beta =", [str(b) for b in beta], "R2 =", str(r2), "SSE =", str(sse))
for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
