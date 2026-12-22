"""Day33 Module5: least squares intro.

When Ax=b has no exact solution, least squares picks x_hat minimizing
||b-Ax||^2. Normal equations: A^T A x_hat = A^T b, i.e. residual e=b-Ax_hat
is orthogonal to every column of A (projection of b onto column space).
"""
from fractions import Fraction as F

def fit_line(xs, ys):
    """Least-squares y = a*x + b via normal equations, exact fractions."""
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxx = sum(x * x for x in xs)
    sxy = sum(x * y for x, y in zip(xs, ys))
    det = n * sxx - sx * sx
    a = (n * sxy - sx * sy) / det
    b = (sy * sxx - sx * sxy) / det
    return a, b

def residuals(xs, ys, a, b):
    return [y - (a * x + b) for x, y in zip(xs, ys)]

def sse(res):
    return sum(r * r for r in res)

def main():
    checks = []
    def ck(name, cond):
        checks.append((name, bool(cond)))

    xs = [F(0), F(1), F(2), F(3)]
    ys = [F(1), F(3), F(4), F(6)]
    a, b = fit_line(xs, ys)
    ck("slope a=8/5", a == F(8, 5))
    ck("intercept b=11/10", b == F(11, 10))
    res = residuals(xs, ys, a, b)
    ck("residuals sum to 0 (perp to ones column)", sum(res) == 0)
    ck("x-weighted residuals sum to 0 (perp to x column)",
       sum(x * r for x, r in zip(xs, res)) == 0)
    ck("SSE = 1/5", sse(res) == F(1, 5))
    # Perturbing a either way increases SSE: x_hat is the minimizer.
    ck("a+0.1 worse", sse(residuals(xs, ys, a + F(1, 10), b)) > sse(res))
    ck("a-0.1 worse", sse(residuals(xs, ys, a - F(1, 10), b)) > sse(res))
    ck("b+0.1 worse", sse(residuals(xs, ys, a, b + F(1, 10))) > sse(res))
    # Exact line: SSE 0, recovered exactly.
    ys2 = [2 * x + 1 for x in xs]
    a2, b2 = fit_line(xs, ys2)
    ck("exact line a=2,b=1", (a2, b2) == (F(2), F(1)))
    ck("exact line SSE=0", sse(residuals(xs, ys2, a2, b2)) == 0)
    # Through-origin fit y=cx: c = sum(xy)/sum(xx); emotion example:
    # calm score vs happiness score, roughly happiness = 1.5 * calm.
    calm = [F(2), F(4), F(6)]
    happy = [F(3), F(6), F(10)]
    c = sum(x * y for x, y in zip(calm, happy)) / sum(x * x for x in calm)
    ck("through-origin c=45/28", c == F(45, 28))
    res3 = [y - c * x for x, y in zip(calm, happy)]
    ck("through-origin residual perp to x",
       sum(x * r for x, r in zip(calm, res3)) == 0)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    main()
