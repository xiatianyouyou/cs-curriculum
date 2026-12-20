"""Day 3: numeric verification of Lecture 3 derivatives (central differences)."""
import math

def central(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

checks = []
def check(name, analytic, numeric, tol=1e-6):
    ok = abs(analytic - numeric) < tol
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}: analytic={analytic:.10f} numeric={numeric:.10f}")

# Key limits
for h in (1e-2, 1e-4, 1e-6):
    print(f"h={h:g} sin h/h={math.sin(h)/h:.10f} (cos h-1)/h={(math.cos(h)-1)/h:.3e}")
check("lim sin h/h -> 1 (h=1e-6)", 1.0, math.sin(1e-6) / 1e-6, tol=1e-9)

# sin' = cos, cos' = -sin at several points
for x in (0.0, 0.7, math.pi / 2, 2.5, -1.3):
    check(f"sin'({x:.3f})=cos", math.cos(x), central(math.sin, x))
    check(f"cos'({x:.3f})=-sin", -math.sin(x), central(math.cos, x))

# Product: (x^2 sin x)' = 2x sin x + x^2 cos x ; at pi/2 equals pi
f = lambda x: x * x * math.sin(x)
fp = lambda x: 2 * x * math.sin(x) + x * x * math.cos(x)
for x in (0.4, math.pi / 2, 3.0):
    check(f"(x^2 sin x)'({x:.3f})", fp(x), central(f, x))
check("(x^2 sin x)'(pi/2)=pi", math.pi, fp(math.pi / 2), tol=1e-12)

# Quotient: tan' = sec^2 ; sec' = sec tan
check("tan'(0.5)=sec^2", 1 / math.cos(0.5) ** 2, central(math.tan, 0.5))
sec = lambda x: 1 / math.cos(x)
check("sec'(0.5)=sec tan", sec(0.5) * math.tan(0.5), central(sec, 0.5))

# Tangent line y = x cos x at pi is y = -x
g = lambda x: x * math.cos(x)
gp = lambda x: math.cos(x) - x * math.sin(x)
check("(x cos x)'(pi)=-1", -1.0, gp(math.pi), tol=1e-12)
check("(x cos x)'(pi) numeric", gp(math.pi), central(g, math.pi))

# (sin x / x)' at pi/2 = -4/pi^2
sinc = lambda x: math.sin(x) / x
check("(sin x/x)'(pi/2)=-4/pi^2", -4 / math.pi ** 2, central(sinc, math.pi / 2))

# Small-angle error ~ x^3/6
err = 0.1 - math.sin(0.1)
print(f"small-angle error at 0.1: {err:.6e}, x^3/6={0.1**3/6:.6e}")
check("error approx x^3/6 (rel tol via abs 1e-7)", 0.1 ** 3 / 6, err, tol=1e-7)

print(f"\n{sum(checks)}/{len(checks)} checks passed")
assert all(checks)
