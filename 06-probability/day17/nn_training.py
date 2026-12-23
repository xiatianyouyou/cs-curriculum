"""Module 6 Day 17: neural-net training tricks, each shown numerically.

1. Standardization: badly scaled features make GD crawl (ill-conditioned).
2. Initialization: zero init keeps hidden units identical forever
   (symmetry never breaks); Xavier scaling keeps activation variance
   roughly constant across layers instead of exploding/vanishing.
3. Overfitting: high-degree fit memorizes noise (train MSE down, test
   MSE up); ridge (weight decay) pulls it back.
"""
import math, random

def mse(pred, y):
    return sum((p - t) ** 2 for p, t in zip(pred, y)) / len(y)

# --- 1. standardization vs raw scale, linear regression by GD ---
def gd_linear(X, y, lr, steps):
    w = [0.0] * len(X[0]); b = 0.0
    n = len(X)
    for _ in range(steps):
        gw = [0.0] * len(w); gb = 0.0
        for xi, yi in zip(X, y):
            err = sum(wj * xj for wj, xj in zip(w, xi)) + b - yi
            for j in range(len(w)):
                gw[j] += 2 * err * xi[j] / n
            gb += 2 * err / n
        w = [wj - lr * g for wj, g in zip(w, gw)]; b -= lr * gb
    return mse([sum(wj * xj for wj, xj in zip(w, xi)) + b for xi in X], y)

random.seed(7)
# y depends on a small-scale feature; a huge-scale irrelevant-ish feature
# wrecks the conditioning for a single shared learning rate.
data = []
for _ in range(60):
    small = random.uniform(-1, 1)
    big = random.uniform(-1000, 1000)
    data.append(([small, big], 3 * small + 0.001 * big))
X = [d[0] for d in data]; y = [d[1] for d in data]
raw_loss = gd_linear(X, y, lr=1e-7, steps=300)          # lr must suit big feature
means = [sum(col) / len(col) for col in zip(*X)]
stds = [math.sqrt(sum((v - m) ** 2 for v in col) / len(col))
        for col, m in zip(zip(*X), means)]
Xs = [[(v - means[j]) / stds[j] for j, v in enumerate(row)] for row in X]
std_loss = gd_linear(Xs, y, lr=0.1, steps=300)

# --- 2a. zero init: hidden units never differentiate ---
def mlp_step(W1, W2, x, target, lr=0.1):
    h = [math.tanh(sum(w * xi for w, xi in zip(row, x))) for row in W1]
    out = sum(w * hi for w, hi in zip(W2, h))
    d_out = 2 * (out - target)
    dW2 = [d_out * hi for hi in h]
    dW1 = [[d_out * W2[i] * (1 - h[i] ** 2) * xj for xj in x] for i in range(len(W1))]
    W1 = [[w - lr * g for w, g in zip(row, grow)] for row, grow in zip(W1, dW1)]
    W2 = [w - lr * g for w, g in zip(W2, dW2)]
    return W1, W2

W1 = [[0.0, 0.0]] * 3; W2 = [0.0, 0.0, 0.0]
for _ in range(50):
    W1, W2 = mlp_step([row[:] for row in W1], W2[:], [1.0, -1.0], 1.0)
zero_rows_identical = W1[0] == W1[1] == W1[2]

random.seed(3)
W1r = [[random.gauss(0, 0.5) for _ in range(2)] for _ in range(3)]
W2r = [random.gauss(0, 0.5) for _ in range(3)]
for _ in range(50):
    W1r, W2r = mlp_step(W1r, W2r, [1.0, -1.0], 1.0)
rand_rows_differ = not (W1r[0] == W1r[1] == W1r[2])

# --- 2b. Xavier vs naive init: activation variance across layers ---
def layer_variance(scale, layers=10, width=200, seed=1):
    rng = random.Random(seed)
    a = [rng.gauss(0, 1) for _ in range(width)]
    for _ in range(layers):
        W = [[rng.gauss(0, scale) for _ in range(width)] for _ in range(width)]
        a = [math.tanh(sum(w * v for w, v in zip(row, a)) / math.sqrt(width)
                        if scale == 1.0 else
                        sum(w * v for w, v in zip(row, a))) for row in W]
    m = sum(a) / len(a)
    return sum((v - m) ** 2 for v in a) / len(a)

# naive: W~N(0,1) unscaled sum over 200 inputs -> tanh saturates to +-1
def saturated_fraction(scale, seed=1):
    rng = random.Random(seed)
    a = [rng.gauss(0, 1) for _ in range(200)]
    for _ in range(5):
        W = [[rng.gauss(0, scale) for _ in range(200)] for _ in range(200)]
        a = [math.tanh(sum(w * v for w, v in zip(row, a))) for row in W]
    return sum(1 for v in a if abs(v) > 0.99) / len(a)

naive_sat = saturated_fraction(1.0)                 # N(0,1): saturates
xavier_sat = saturated_fraction(1 / math.sqrt(200)) # Xavier-ish: stays alive

# --- 3. overfitting + ridge, polynomial regression ---
def polyfit(xs, ys, deg, lam=0.0):
    # normal equations with ridge, solved by Gaussian elimination
    n = deg + 1
    A = [[sum(x ** (i + j) for x in xs) + (lam if i == j else 0)
          for j in range(n)] for i in range(n)]
    b = [sum(y * x ** i for x, y in zip(xs, ys)) for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]; b[c], b[p] = b[p], b[c]
        for r in range(n):
            if r != c:
                f = A[r][c] / A[c][c]
                A[r] = [v - f * u for v, u in zip(A[r], A[c])]
                b[r] -= f * b[c]
    return [b[i] / A[i][i] for i in range(n)]

def polyval(coef, x):
    return sum(c * x ** i for i, c in enumerate(coef))

random.seed(11)
train_x = [i / 10 - 1 for i in range(21)]
train_y = [x * x + random.gauss(0, 0.15) for x in train_x]
test_x = [i / 20 - 1 for i in range(41)]
test_y = [x * x for x in test_x]
c2 = polyfit(train_x, train_y, 2)
c9 = polyfit(train_x, train_y, 9)
c9r = polyfit(train_x, train_y, 9, lam=0.1)  # swept: 0.1 best, >=2 hurts
train2 = mse([polyval(c2, x) for x in train_x], train_y)
train9 = mse([polyval(c9, x) for x in train_x], train_y)
test2 = mse([polyval(c2, x) for x in test_x], test_y)
test9 = mse([polyval(c9, x) for x in test_x], test_y)
test9r = mse([polyval(c9r, x) for x in test_x], test_y)

def run_tests():
    checks = []
    def check(name, cond): checks.append((name, bool(cond)))
    check("standardized GD far lower loss", std_loss < raw_loss / 10)
    check("standardized loss small", std_loss < 0.05)
    check("zero init units stay identical", zero_rows_identical)
    check("random init units differentiate", rand_rows_differ)
    check("naive init saturates tanh", naive_sat > 0.8)
    check("xavier init avoids saturation", xavier_sat < 0.1)
    check("deg9 train MSE < deg2 train MSE", train9 < train2)
    check("deg9 test MSE > deg2 test MSE (overfit)", test9 > test2)
    check("ridge improves deg9 test MSE", test9r < test9)
    check("deg2 recovers ~x^2", abs(c2[2] - 1) < 0.3 and abs(c2[1]) < 0.3)
    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"raw_loss={raw_loss:.4f} std_loss={std_loss:.4f} "
          f"naive_sat={naive_sat:.2f} xavier_sat={xavier_sat:.2f} "
          f"train2={train2:.4f} train9={train9:.4f} test2={test2:.4f} "
          f"test9={test9:.4f} test9_ridge={test9r:.4f}")
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    run_tests()
