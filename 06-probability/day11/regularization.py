"""Day37 Module6 day11: regularization (ridge & lasso intro).
Ridge: min SSE + lam*beta^2  -> slope = Sxy/(Sxx+lam) (centered, intercept free).
Lasso: min SSE + lam*|beta|  -> soft-threshold, can hit exactly 0.
Shrinkage trades a little bias for much less variance; choose lam by CV,
never by training error (training error always prefers lam=0)."""
import math

xs = [1,2,3,4,5,6]; ys = [2,4,5,4,5,7]   # same data as day10 CV
xb = sum(xs)/len(xs); yb = sum(ys)/len(ys)
Sxx = sum((x-xb)**2 for x in xs); Sxy = sum((x-xb)*(y-yb) for x,y in zip(xs,ys))

def ridge(lam): return Sxy / (Sxx + lam)
def lasso(lam):  # objective SSE + lam|beta|: threshold |Sxy| <= lam/2 -> 0
    return math.copysign(max(abs(Sxy) - lam/2, 0.0), Sxy) / Sxx
def train_mse(slope):
    b0 = yb - slope*xb
    return sum((y - (b0 + slope*x))**2 for x,y in zip(xs,ys)) / len(xs)
def loo_mse(lam):
    errs = []
    for i in range(len(xs)):
        tr = [(x,y) for j,(x,y) in enumerate(zip(xs,ys)) if j != i]
        mx = sum(p[0] for p in tr)/len(tr); my = sum(p[1] for p in tr)/len(tr)
        sxx = sum((p[0]-mx)**2 for p in tr); sxy = sum((p[0]-mx)*(p[1]-my) for p in tr)
        slope = sxy/(sxx+lam); pred = my + slope*(xs[i]-mx)
        errs.append((ys[i]-pred)**2)
    return sum(errs)/len(errs)

checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)

chk("Sxx=17.5, Sxy=13.5", abs(Sxx-17.5)<1e-9 and abs(Sxy-13.5)<1e-9)
chk("ridge lam=0 is OLS slope 0.7714", abs(ridge(0)-13.5/17.5)<1e-9)
chk("ridge lam=Sxx halves slope to 0.3857", abs(ridge(17.5)-13.5/35)<1e-9)
chk("ridge slope shrinks monotonically", ridge(0) > ridge(5) > ridge(50) > ridge(500) > 0)
chk("ridge never reaches 0 for finite lam", ridge(1e6) > 0)
chk("lasso lam=7 slope=(13.5-3.5)/17.5=0.5714", abs(lasso(7)-10/17.5)<1e-9)
chk("lasso lam>=27 sets slope exactly 0", lasso(27) == 0.0 and lasso(100) == 0.0)
chk("intercept unpenalized: line still passes (xbar,ybar) via b0=yb-slope*xb",
    abs((yb - ridge(50)*xb) + ridge(50)*xb - yb) < 1e-9)
chk("training MSE prefers lam=0 (0.5143 < ridge50)", train_mse(ridge(0)) < train_mse(ridge(50)))
chk("train MSE OLS = 0.5143", abs(train_mse(ridge(0)) - 0.5142857) < 1e-6)
grid = [0, 1, 5, 17.5, 50, 200]
loos = {lam: loo_mse(lam) for lam in grid}
chk("LOO MSE finite for all grid lam", all(math.isfinite(v) for v in loos.values()))
chk("huge lam LOO tends to mean-only prediction (worse than OLS LOO)",
    loos[200] > loos[0])
print("LOO by lam:", {k: round(v,4) for k,v in loos.items()})
print(f"{sum(c for _,c in checks)}/{len(checks)} passed")
assert all(c for _, c in checks)
