"""Module 6 day13: decision trees intro. Pure python, self-checking.
Greedy recursive splitting: choose split minimizing weighted Gini impurity
(or maximizing information gain). Depth/min_samples control overfitting
(bias-variance from day12: deep tree = low bias, high variance).
"""
import math
from collections import Counter

def close(a, b, tol=1e-9): return abs(a - b) < tol
checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)

def gini(labels):
    n = len(labels)
    if n == 0: return 0.0
    return 1.0 - sum((c / n) ** 2 for c in Counter(labels).values())

def entropy(labels):
    n = len(labels)
    if n == 0: return 0.0
    return -sum((c / n) * math.log2(c / n) for c in Counter(labels).values())

check("gini pure = 0", close(gini([1, 1, 1]), 0.0))
check("gini 50/50 = 0.5", close(gini([0, 0, 1, 1]), 0.5))
check("entropy 50/50 = 1 bit", close(entropy([0, 0, 1, 1]), 1.0))
check("entropy pure = 0", close(entropy([0, 0]), 0.0))

def best_split(X, y):
    """Return (weighted_gini, feature, threshold) of best binary split."""
    best = (float('inf'), None, None)
    for f in range(len(X[0])):
        vals = sorted(set(r[f] for r in X))
        for a, b in zip(vals, vals[1:]):
            thr = (a + b) / 2
            left = [y[i] for i in range(len(y)) if X[i][f] <= thr]
            right = [y[i] for i in range(len(y)) if X[i][f] > thr]
            wg = (len(left) * gini(left) + len(right) * gini(right)) / len(y)
            if wg < best[0]:
                best = (wg, f, thr)
    return best

# Emotion-word toy data: feature0=intensity, feature1=word length(noise)
# label 1 = strong positive. True rule: intensity > 3.5
X = [[1, 5], [2, 3], [3, 6], [3, 2], [4, 4], [5, 3], [6, 5], [7, 2]]
y = [0, 0, 0, 0, 1, 1, 1, 1]
wg, f, thr = best_split(X, y)
check("best split is intensity<=3.5, weighted gini 0", f == 0 and close(thr, 3.5) and close(wg, 0.0))
check("info gain of perfect split = 1 bit", close(entropy(y) - 0.0, 1.0))

class Node:
    def __init__(self, pred, feature=None, thr=None, left=None, right=None):
        self.pred, self.feature, self.thr = pred, feature, thr
        self.left, self.right = left, right

def build(X, y, depth=0, max_depth=3, min_samples=1):
    pred = Counter(y).most_common(1)[0][0]
    if len(set(y)) == 1 or depth == max_depth or len(y) < 2 * min_samples:
        return Node(pred)
    wg, f, thr = best_split(X, y)
    if f is None or wg >= gini(y):  # no improvement
        return Node(pred)
    li = [i for i in range(len(y)) if X[i][f] <= thr]
    ri = [i for i in range(len(y)) if X[i][f] > thr]
    if len(li) < min_samples or len(ri) < min_samples:
        return Node(pred)
    return Node(pred, f, thr,
                build([X[i] for i in li], [y[i] for i in li], depth + 1, max_depth, min_samples),
                build([X[i] for i in ri], [y[i] for i in ri], depth + 1, max_depth, min_samples))

def predict(node, x):
    while node.feature is not None:
        node = node.left if x[node.feature] <= node.thr else node.right
    return node.pred

tree = build(X, y)
check("tree fits training data 8/8", all(predict(tree, X[i]) == y[i] for i in range(8)))
check("tree generalizes: intensity 8 -> 1, intensity 0 -> 0",
      predict(tree, [8, 9]) == 1 and predict(tree, [0, 1]) == 0)

# XOR: a stump (depth1) cannot solve it, depth2 can. Greedy still works here
# because after first split each side splits perfectly... but first split gain
# is zero, so our no-improvement guard stops. Force depth2 without guard:
Xx = [[0, 0], [0, 1], [1, 0], [1, 1]]
yx = [0, 1, 1, 0]
stump = build(Xx, yx, max_depth=1)
acc_stump = sum(predict(stump, Xx[i]) == yx[i] for i in range(4))
check("XOR stump stuck at 2/4 (zero-gain first split)", acc_stump == 2)

def build_forced(X, y, depth=0, max_depth=2):
    pred = Counter(y).most_common(1)[0][0]
    if len(set(y)) == 1 or depth == max_depth:
        return Node(pred)
    wg, f, thr = best_split(X, y)
    li = [i for i in range(len(y)) if X[i][f] <= thr]
    ri = [i for i in range(len(y)) if X[i][f] > thr]
    return Node(pred, f, thr,
                build_forced([X[i] for i in li], [y[i] for i in li], depth + 1, max_depth),
                build_forced([X[i] for i in ri], [y[i] for i in ri], depth + 1, max_depth))

deep = build_forced(Xx, yx)
check("XOR depth-2 tree (forced splits) = 4/4",
      all(predict(deep, Xx[i]) == yx[i] for i in range(4)))

# Overfitting: one flipped label; deep tree memorizes it, min_samples=2 resists
Xn = [[i] for i in range(1, 9)]
yn = [0, 0, 0, 0, 1, 1, 0, 1]  # x=7 flipped (noise)
mem = build(Xn, yn, max_depth=5, min_samples=1)
check("deep tree memorizes noise: train 8/8, predict(7)=0",
      all(predict(mem, Xn[i]) == yn[i] for i in range(8)) and predict(mem, [7]) == 0)
reg = build(Xn, yn, max_depth=5, min_samples=3)
check("min_samples=3 resists noise: predict(7)=1 (majority region)",
      predict(reg, [7]) == 1)

passed = sum(1 for _, ok in checks if ok)
print(f"{passed}/{len(checks)} checks passed")
assert passed == len(checks)
