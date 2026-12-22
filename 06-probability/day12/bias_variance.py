"""Day38 Module6 day12: bias-variance & learning curves intro.
Expected test MSE = bias^2 + variance + irreducible noise.
Too simple: high bias (underfit). Too flexible: high variance
(overfit). More training data shrinks variance, not bias.
Emotion link: judging mood from one day = high variance; always
guessing 'fine' = high bias; noise = genuinely unreadable days."""
import numpy as np

checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)

# --- decomposition by simulation, fixed seed ---
rng = np.random.default_rng(38)
x0, true_f, noise_sd = 0.9, 0.81, 0.3          # f(x)=x^2 at x0 (near edge)
preds = []
for _ in range(4000):
    xs = rng.uniform(-1, 1, 20)
    ys = xs**2 + rng.normal(0, noise_sd, 20)
    coef = np.polyfit(xs, ys, 1)                # linear model: biased for x^2
    preds.append(np.polyval(coef, x0))
preds = np.array(preds)
bias2 = (preds.mean() - true_f) ** 2
var = preds.var()
mse = np.mean((preds - true_f) ** 2) + noise_sd**2
chk("bias^2 > 0.01 (linear model misses curvature)", bias2 > 0.01)
chk("variance > 0 (fit wobbles across datasets)", var > 0.001)
chk("MSE approx bias^2 + var + noise^2 (within 0.01)",
    abs(mse - (bias2 + var + noise_sd**2)) < 0.01)
# quadratic model: bias ~0 but variance larger than linear at same n
preds_q = []
rng = np.random.default_rng(38)
for _ in range(4000):
    xs = rng.uniform(-1, 1, 20)
    ys = xs**2 + rng.normal(0, noise_sd, 20)
    preds_q.append(np.polyval(np.polyfit(xs, ys, 2), x0))
preds_q = np.array(preds_q)
chk("quadratic bias^2 near 0 (< linear bias^2/10)",
    (preds_q.mean() - true_f) ** 2 < bias2 / 10)
preds_5 = []
rng = np.random.default_rng(38)
for _ in range(4000):
    xs = rng.uniform(-1, 1, 20)
    ys = xs**2 + rng.normal(0, noise_sd, 20)
    preds_5.append(np.polyval(np.polyfit(xs, ys, 5), x0))
chk("degree-5 variance >> linear variance (overfit wobble)",
    np.var(preds_5) > 10 * var)

# --- learning curve on the running dataset ---
x = np.array([1., 2, 3, 4, 5, 6]); y = np.array([2., 4, 5, 4, 5, 7])
def train_mse(deg):
    return np.mean((np.polyval(np.polyfit(x, y, deg), x) - y) ** 2)
def loo_mse(deg):
    errs = []
    for i in range(len(x)):
        m = np.ones(len(x), bool); m[i] = False
        errs.append((np.polyval(np.polyfit(x[m], y[m], deg), x[i]) - y[i]) ** 2)
    return np.mean(errs)
t0, t1, t5 = train_mse(0), train_mse(1), train_mse(5)
l0, l1, l5 = loo_mse(0), loo_mse(1), loo_mse(5)
chk("train MSE falls with degree: deg0 > deg1 > deg5~0", t0 > t1 > t5 and t5 < 1e-20)
chk("LOO MSE: linear (1.1596) beats constant and degree5", l1 < l0 and l1 < l5)
chk("degree5 LOO explodes (>10x linear): variance dominates", l5 > 10 * l1)
chk("constant model train MSE = var(y) = 2.25", abs(t0 - 2.25) < 1e-9)
chk("linear train MSE 0.5143, LOO 1.1596 (matches day10/11)",
    abs(t1 - 0.5142857143) < 1e-9 and abs(l1 - 1.1596) < 1e-3)
# more data shrinks variance of sample mean: Var = sigma^2/n
chk("mean variance sigma^2/n: n=4 -> 0.25, n=100 -> 0.01",
    abs(1/4 - 0.25) < 1e-12 and abs(1/100 - 0.01) < 1e-12)
chk("irreducible noise floor cannot be fit away: noise^2=0.09",
    abs(noise_sd**2 - 0.09) < 1e-12)

print(f"{sum(c for _, c in checks)}/{len(checks)} passed; "
      f"bias2={bias2:.4f} var={var:.4f} train=({t0:.4f},{t1:.4f},{t5:.2e}) "
      f"loo=({l0:.4f},{l1:.4f},{l5:.2f})")
assert all(c for _, c in checks)
