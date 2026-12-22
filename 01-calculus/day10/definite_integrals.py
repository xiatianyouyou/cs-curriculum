"""Day 10: Lecture 11 definite integrals — Riemann sums, properties, FTC check."""
import math

def riemann(f, a, b, n, rule="mid"):
    h = (b - a) / n
    if rule == "right":
        return h * sum(f(a + (i + 1) * h) for i in range(n))
    if rule == "left":
        return h * sum(f(a + i * h) for i in range(n))
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))

checks = []
def check(name, got, want, tol=1e-6):
    ok = abs(got - want) < tol
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got:.8f} want {want:.8f}")

# 1. x^2 on [0,1] -> 1/3, right sum converges from above
check("int x^2 [0,1] mid n=10000", riemann(lambda x: x*x, 0, 1, 10000), 1/3, 1e-7)
check("right-sum formula n=1000", (1000*1001*2001/6)/1000**3,
      riemann(lambda x: x*x, 0, 1, 1000, "right"), 1e-12)
# 2. polynomial via FTC value 6
check("int 3x^2-2x+1 [0,2]", riemann(lambda x: 3*x*x-2*x+1, 0, 2, 10000), 6.0, 1e-7)
# 3. properties
f = lambda x: math.sin(x) + x
check("swap limits negates", riemann(f, 0, 2, 5000), -riemann(f, 2, 0, 5000), 1e-9)
check("additivity", riemann(f, 0, 3, 9000), riemann(f, 0, 1, 3000) + riemann(f, 1, 3, 6000), 1e-6)
g = lambda x: x*x
check("linearity 2f-3g", riemann(lambda x: 2*f(x)-3*g(x), 0, 1, 8000),
      2*riemann(f, 0, 1, 8000) - 3*riemann(g, 0, 1, 8000), 1e-9)
# 4. average value sin on [0,pi] = 2/pi
check("avg sin [0,pi]", riemann(math.sin, 0, math.pi, 10000)/math.pi, 2/math.pi, 1e-7)
# 5. odd/even on symmetric interval
check("int x^3 [-1,1]=0", riemann(lambda x: x**3, -1, 1, 10000), 0.0, 1e-9)
check("int x^2 [-1,1]=2/3", riemann(lambda x: x*x, -1, 1, 10000), 2/3, 1e-7)
# 6. e^(-x^2): no elementary antiderivative, numeric ~0.7468241807, error shrinks
exact = math.sqrt(math.pi)/2 * math.erf(1)
e100 = abs(riemann(lambda x: math.exp(-x*x), 0, 1, 100) - exact)
e10000 = abs(riemann(lambda x: math.exp(-x*x), 0, 1, 10000) - exact)
check("int e^-x^2 [0,1]", riemann(lambda x: math.exp(-x*x), 0, 1, 10000), exact, 1e-8)
checks.append(e10000 < e100 / 100)
print(f"{'PASS' if checks[-1] else 'FAIL'} midpoint error shrinks ~1/n^2: {e100:.2e} -> {e10000:.2e}")
# FTC preview: derivative of accumulation function F(x)=int_0^x t^2 dt is x^2
F = lambda x: riemann(lambda t: t*t, 0, x, 4000)
check("F'(1.5) numeric = 2.25", (F(1.5+1e-4)-F(1.5-1e-4))/2e-4, 2.25, 1e-3)

print(f"\n{sum(checks)}/{len(checks)} pass")
assert all(checks)
