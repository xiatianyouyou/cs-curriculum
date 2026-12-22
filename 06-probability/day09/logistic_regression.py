"""Day35 模块6 逻辑回归入门: sigmoid, log-odds, log loss, gradient descent fit.
Emotion sync: x=calm score, y=1 happy day; predict P(happy)."""
import math

def sigmoid(z):
    return 1/(1+math.exp(-z)) if z >= 0 else math.exp(z)/(1+math.exp(z))

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

chk("sigmoid(0)=0.5", sigmoid(0) == 0.5)
chk("sigmoid(-z)=1-sigmoid(z)", abs(sigmoid(-2) - (1-sigmoid(2))) < 1e-12)
chk("logit inverts sigmoid", abs(math.log(sigmoid(1.5)/(1-sigmoid(1.5))) - 1.5) < 1e-12)
# odds ratio: beta=ln2 -> x+1 doubles odds
chk("odds ratio exp(beta)=2", abs(math.exp(math.log(2)) - 2) < 1e-12)
# log loss: perfect confident ~0, coin flip = ln2
def logloss(p, y): return -(y*math.log(p) + (1-y)*math.log(1-p))
chk("logloss(0.5)=ln2", abs(logloss(0.5, 1) - math.log(2)) < 1e-12)
chk("logloss rewards confidence when right", logloss(0.9, 1) < logloss(0.6, 1) < logloss(0.6, 0))

# Fit y ~ sigmoid(b0 + b1 x) by gradient descent (full batch, L2 small for stability)
data = [(1,0),(2,0),(3,0),(4,1),(5,0),(6,1),(7,1),(8,1),(9,1),(3,1)]  # calm -> happy
b0, b1, lr, lam = 0.0, 0.0, 0.1, 0.01
def total_loss(b0, b1):
    return sum(logloss(sigmoid(b0+b1*x), y) for x, y in data)/len(data) + lam*(b0*b0+b1*b1)
loss0 = total_loss(b0, b1)
for _ in range(3000):
    g0 = sum(sigmoid(b0+b1*x)-y for x, y in data)/len(data) + 2*lam*b0
    g1 = sum((sigmoid(b0+b1*x)-y)*x for x, y in data)/len(data) + 2*lam*b1
    b0 -= lr*g0; b1 -= lr*g1
chk("GD lowers log loss", total_loss(b0, b1) < loss0 - 0.1)
chk("slope positive (calmer -> happier)", b1 > 0)
acc = sum((sigmoid(b0+b1*x) >= 0.5) == bool(y) for x, y in data)/len(data)
chk("train accuracy >= 0.8", acc >= 0.8)
chk("P(happy|calm=9) > P(happy|calm=1)", sigmoid(b0+9*b1) > sigmoid(b0+b1))
chk("probabilities in (0,1)", all(0 < sigmoid(b0+b1*x) < 1 for x, _ in data))
# decision boundary x* where p=0.5 i.e. b0+b1 x*=0, inside data range
xstar = -b0/b1
chk("boundary inside [1,9] and p=0.5 there", 1 <= xstar <= 9 and abs(sigmoid(b0+b1*xstar)-0.5) < 1e-9)
print(f"b0={b0:.3f} b1={b1:.3f} acc={acc:.2f} boundary x*={xstar:.2f} loss {loss0:.3f}->{total_loss(b0,b1):.3f}")

for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
