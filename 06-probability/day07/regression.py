"""Day33 Module6: simple linear regression intro.

Slope a = Sxy/Sxx = r * sy/sx; r in [-1,1] measures linear strength;
R^2 = 1 - SSE/SST is the share of variance explained by the line.
"""
import math
from fractions import Fraction as F

def regress(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    a = sxy / sxx
    b = my - a * mx
    r = float(sxy) / math.sqrt(float(sxx * syy))
    sse = sum((y - (a * x + b)) ** 2 for x, y in zip(xs, ys))
    return a, b, r, sse, syy

def main():
    checks = []
    def ck(name, cond):
        checks.append((name, bool(cond)))

    xs = [F(0), F(1), F(2), F(3)]
    ys = [F(1), F(3), F(4), F(6)]
    a, b, r, sse, sst = regress(xs, ys)
    ck("slope 8/5", a == F(8, 5))
    ck("intercept 11/10", b == F(11, 10))
    ck("SST = 13", sst == 13)
    ck("SSE = 1/5", sse == F(1, 5))
    ck("R^2 = 64/65", 1 - sse / sst == F(64, 65))
    ck("r^2 = R^2", abs(r * r - 64 / 65) < 1e-12)
    ck("r positive near 0.992", 0.99 < r < 1.0)
    ck("predict x=4 -> 7.5", a * 4 + b == F(15, 2))
    ck("line passes through (xbar,ybar)", a * F(3, 2) + b == F(7, 2))
    # Perfect negative relation: r = -1.
    _, _, r_neg, sse_neg, _ = regress(xs, [F(6), F(4), F(2), F(0)])
    ck("perfect negative r=-1", abs(r_neg + 1) < 1e-12 and sse_neg == 0)
    # No linear relation (symmetric U): slope 0, r 0.
    a_u, _, r_u, _, _ = regress([F(-2), F(-1), F(1), F(2)],
                                 [F(4), F(1), F(1), F(4)])
    ck("U-shape slope 0, r 0", a_u == 0 and abs(r_u) < 1e-12)
    # Emotion example: calm -> happiness, strong positive r.
    _, _, r_e, _, _ = regress([F(2), F(4), F(6), F(8)],
                               [F(3), F(5), F(8), F(10)])
    ck("calm-happiness r > 0.98", r_e > 0.98)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    main()
