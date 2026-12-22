"""Day 5: exponentials & logarithms - numeric verification."""
import math

checks = 0
def check(name, got, want, tol=1e-6):
    global checks
    ok = abs(got - want) < tol
    checks += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}: got={got:.10g} want={want:.10g}")
    assert ok, name

def deriv(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

# M(a) = slope of a^x at 0 = ln a
for a in (2, 3, 10, math.e):
    check(f"M({a:.4g})=ln a", deriv(lambda x, a=a: a ** x, 0.0), math.log(a), 1e-7)
check("M(2)<1<M(3)", 1 if math.log(2) < 1 < math.log(3) else 0, 1)

# (e^x)' = e^x, (a^x)' = a^x ln a
for x in (-1.0, 0.0, 0.7, 2.0):
    check(f"(e^x)' at {x}", deriv(math.exp, x), math.exp(x), 1e-6)
    check(f"(2^x)' at {x}", deriv(lambda t: 2 ** t, x), (2 ** x) * math.log(2), 1e-6)

# (ln x)' = 1/x, (log10 x)' = 1/(x ln 10)
for x in (0.5, 1.0, 3.0):
    check(f"(ln x)' at {x}", deriv(math.log, x), 1 / x, 1e-7)
    check(f"(log10 x)' at {x}", deriv(math.log10, x), 1 / (x * math.log(10)), 1e-7)

# Chain/product examples from Problem 4
check("(e^sinx)' at 0.4", deriv(lambda x: math.exp(math.sin(x)), 0.4),
      math.exp(math.sin(0.4)) * math.cos(0.4))
check("(2^x^2)' at 1.1", deriv(lambda x: 2 ** (x * x), 1.1),
      2 ** 1.21 * math.log(2) * 2.2)
check("(ln(x^2+1))' at 0.9", deriv(lambda x: math.log(x * x + 1), 0.9), 1.8 / 1.81)
check("(x e^x)' at 1.3", deriv(lambda x: x * math.exp(x), 1.3), math.exp(1.3) * 2.3)
check("(ln|sinx|)'=cot at 0.8", deriv(lambda x: math.log(abs(math.sin(x))), 0.8),
      1 / math.tan(0.8))

# Logarithmic differentiation: x^x and (x^2+1)^sinx
for x in (0.5, 1.0, 1.5):
    check(f"(x^x)' at {x}", deriv(lambda t: t ** t, x), x ** x * (math.log(x) + 1))
check("x^x min value e^(-1/e)", (1 / math.e) ** (1 / math.e), math.exp(-1 / math.e), 1e-12)
x = 0.6
f = lambda t: (t * t + 1) ** math.sin(t)
check("((x^2+1)^sinx)' at 0.6", deriv(f, x),
      f(x) * (math.cos(x) * math.log(x * x + 1) + math.sin(x) * 2 * x / (x * x + 1)))

# e as limit, solving, doubling, inverse slopes
check("(1+1/n)^n -> e (n=1e6)", (1 + 1 / 1e6) ** 1e6, math.e, 1e-5)
check("e^(2x)=5 solution", math.exp(2 * math.log(5) / 2), 5.0, 1e-12)
check("doubling time k=0.03", math.exp(0.03 * math.log(2) / 0.03), 2.0, 1e-12)
check("inverse slopes reciprocal at a=1.2",
      deriv(math.exp, 1.2) * deriv(math.log, math.exp(1.2)), 1.0, 1e-6)

print(f"\n{checks}/{checks} checks pass")
