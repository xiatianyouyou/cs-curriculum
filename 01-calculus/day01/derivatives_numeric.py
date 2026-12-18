"""MIT 18.01 Lecture 1: derivative as limit of secant slopes.
Numeric verification of the analytic results derived in problems.md.
"""
import math

def secant_slope(f, x0, h):
    return (f(x0 + h) - f(x0)) / h

def check(name, got, want, tol=1e-6):
    ok = abs(got - want) < tol
    print(f"{'PASS' if ok else 'FAIL'} {name}: got={got:.10g} want={want:.10g}")
    assert ok, name

# 1) f(x)=1/x at x0=2: derivative -1/x0^2 = -0.25; secant slope = -1/(x0(x0+h))
f = lambda x: 1 / x
for h in (1.0, 0.1, 0.01, 0.001):
    check(f"secant 1/x h={h}", secant_slope(f, 2.0, h), -1 / (2.0 * (2.0 + h)), 1e-12)
check("derivative 1/x at 2 (h=1e-7)", secant_slope(f, 2.0, 1e-7), -0.25, 1e-6)
# tangent line at (2, 1/2): y - 1/2 = -1/4 (x-2); x-intercept 2*x0=4, y-intercept 2*y0=1
check("tangent x-intercept = 2*x0", 2.0 + (0 - 0.5) / -0.25, 4.0)
check("tangent y-intercept = 2*y0", 0.5 + -0.25 * (0 - 2.0), 1.0)

# 2) power rule d/dx x^n = n x^(n-1), checked numerically for n=2,3,10 and n=-1
for n, x0 in ((2, 3.0), (3, 1.5), (10, 1.1), (-1, 2.0)):
    check(f"power rule n={n} x={x0}", secant_slope(lambda x, n=n: x**n, x0, 1e-7),
          n * x0**(n - 1), 1e-4)
# lecture example: d/dx (x^2 + 3x^10) = 2x + 30x^9
check("d/dx(x^2+3x^10) at 1", secant_slope(lambda x: x**2 + 3 * x**10, 1.0, 1e-7), 32.0, 1e-4)

# 3) pumpkin y = 400 - 16 t^2 (feet, seconds): hits ground at t=5
y = lambda t: 400 - 16 * t * t
check("y(5)=0", y(5.0), 0.0)
check("average speed 0..5 = 80 ft/s", abs(y(5.0) - y(0.0)) / 5.0, 80.0)
# instantaneous velocity y'(t) = -32t, so -160 ft/s at impact: twice the average
check("instantaneous velocity at t=5", secant_slope(y, 5.0, 1e-7), -160.0, 1e-4)
check("instantaneous velocity at t=2", secant_slope(y, 2.0, 1e-7), -64.0, 1e-4)

# 4) secant table for f(x)=x^2 at x0=3: slope is exactly 6+h -> 6
print("\nsecant slopes of x^2 at x0=3 (exact value 6+h):")
for h in (1.0, 0.1, 0.01, 0.001, 0.0001):
    s = secant_slope(lambda x: x * x, 3.0, h)
    print(f"  h={h:<7} slope={s:.6f}")
    check(f"x^2 secant h={h}", s, 6 + h, 1e-9)

# 5) floating-point limit: h too small destroys the difference quotient.
#    This is why the derivative is a limit, not 'h = 0' or 'h = 1e-16'.
print("\nwhy h cannot just be tiny (f(x)=x^2 at 3, true derivative 6):")
for h in (1e-4, 1e-8, 1e-12, 1e-16):
    print(f"  h={h:<6g} slope={secant_slope(lambda x: x * x, 3.0, h):.10f}")

print("\nAll calculus day-01 numeric checks passed.")
