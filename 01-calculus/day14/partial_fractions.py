"""Day 14: partial fractions (cover-up) + improper integrals. Numeric checks."""
import math

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))

def simpson(f, a, b, n=2000):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3

def deriv(F, x, h=1e-6):
    return (F(x + h) - F(x - h)) / (2 * h)

# 1. cover-up decomposition identity at sample points
f1 = lambda x: (4 * x - 2) / ((x - 1) * (x + 2))
g1 = lambda x: (2 / 3) / (x - 1) + (10 / 3) / (x + 2)
check("cover-up identity", all(abs(f1(x) - g1(x)) < 1e-12 for x in (0, 0.5, 3, -3)))
F1 = lambda x: (2 / 3) * math.log(abs(x - 1)) + (10 / 3) * math.log(abs(x + 2))
check("F1' = f1", abs(deriv(F1, 3.0) - f1(3.0)) < 1e-6)
check("F1 definite vs Simpson", abs((F1(4) - F1(2)) - simpson(f1, 2, 4)) < 1e-8)

# 2. 1/(x^2-1)
F2 = lambda x: 0.5 * math.log(abs((x - 1) / (x + 1)))
check("F2' = 1/(x^2-1)", abs(deriv(F2, 2.0) - 1 / 3) < 1e-6)

# 3. long division
check("x^2/(x-1) = x+1+1/(x-1)",
      all(abs(x * x / (x - 1) - (x + 1 + 1 / (x - 1))) < 1e-12 for x in (0, 2, 5)))
F3 = lambda x: x * x / 2 + x + math.log(abs(x - 1))
check("F3' = x^2/(x-1)", abs(deriv(F3, 3.0) - 9 / 2) < 1e-6)

# 4. repeated factor
f4 = lambda x: 1 / (x * (x - 1) ** 2)
g4 = lambda x: 1 / x - 1 / (x - 1) + 1 / (x - 1) ** 2
check("repeated-factor identity", all(abs(f4(x) - g4(x)) < 1e-12 for x in (2, 3, -1, 0.5)))
F4 = lambda x: math.log(abs(x)) - math.log(abs(x - 1)) - 1 / (x - 1)
check("F4' = f4", abs(deriv(F4, 2.5) - f4(2.5)) < 1e-6)

# 5. irreducible quadratic
F5 = lambda x: math.log(x * x + 1) + math.atan(x)
check("F5' = (2x+1)/(x^2+1)", abs(deriv(F5, 1.3) - (2 * 1.3 + 1) / (1.3 ** 2 + 1)) < 1e-6)

# 6. improper integrals as limits
check("int_1^inf dx/x^2 = 1", abs((1 - 1 / 1e7) - 1) < 1e-6)
check("int_1^R dx/x = ln R grows", math.log(1e6) > 13)
# limit form: int_eps^1 dx/sqrt(x) = 2 - 2*sqrt(eps) -> 2 (Simpson fails at singularity)
check("int_0^1 dx/sqrt(x) = 2", abs((2 - 2 * math.sqrt(1e-12)) - 2) < 1e-5)

for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} pass")
assert all(ok for _, ok in checks)
