"""Day 4: MIT 18.01 Lecture 4 — chain rule & implicit differentiation.

Every analytic derivative in problems.md is checked against central
differences [f(x+h)-f(x-h)]/(2h), h=1e-6. Implicit curves are checked by
differentiating the explicit local branch y(x) numerically.
"""
import math

checks = 0
def check(name, got, want, tol=1e-5):
    global checks
    checks += 1
    ok = abs(got - want) < tol
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got:.8f} want {want:.8f}")
    assert ok, name

def central(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

# Problem 1: sin(x^2) and sin^2(x)
for x in (0.3, 1.0, 2.0):
    check(f"d sin(x^2) x={x}", math.cos(x*x) * 2*x,
          central(lambda t: math.sin(t*t), x))
    check(f"d sin^2 x={x}", math.sin(2*x),
          central(lambda t: math.sin(t)**2, x))

# Problem 2: x*sin(3x)
for x in (0.2, math.pi/6, 1.5):
    check(f"d x sin3x x={x:.3f}", math.sin(3*x) + 3*x*math.cos(3*x),
          central(lambda t: t*math.sin(3*t), x))
check("P2 value at pi/6", math.sin(math.pi/2) + 3*(math.pi/6)*math.cos(math.pi/2), 1.0)

# Problem 3: ((x+1)/(x-1))^3
for x in (2.0, 3.5, -0.5):
    check(f"d ((x+1)/(x-1))^3 x={x}", -6*(x+1)**2/(x-1)**4,
          central(lambda t: ((t+1)/(t-1))**3, x))

# Problem 4: circle x^2+y^2=25, y'=-x/y; explicit branch y=sqrt(25-x^2)
for x in (0.0, 3.0, -4.0):
    y = math.sqrt(25 - x*x)
    check(f"circle y' x={x}", -x/y, central(lambda t: math.sqrt(25-t*t), x))
check("circle tangent slope at (3,4)", -3/4, -0.75)
check("radius perp tangent", (4/3) * (-3/4), -1.0)

# Problem 5: x^3+y^3=6xy at (3,3), y'=(2y-x^2)/(y^2-2x)=-1.
# Explicit branch near (3,3): solve y^3-6x*y+x^3=0 for y by bisection on [2,4]
# (function is increasing there for x near 3? check sign change instead).
def folium_y(x):
    lo, hi = 2.5, 4.5  # f dips below 0 near y=sqrt(6); branch through (3,3) is here
    f = lambda y: y**3 - 6*x*y + x**3
    assert f(lo) * f(hi) < 0, (x, f(lo), f(hi))
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2

check("folium branch y(3)", folium_y(3.0), 3.0, tol=1e-9)
check("folium y' at (3,3) implicit vs numeric", (2*3-9)/(9-6),
      central(folium_y, 3.0, h=1e-5), tol=1e-4)

# Problem 6: dV/dt = 4 pi r^2 dr/dt, r=5, dr/dt=2 -> 200 pi
check("balloon dV/dt", 4*math.pi*25*2, 200*math.pi, tol=1e-9)
# numeric: r(t)=5+2t, differentiate V(t) at t=0
check("balloon dV/dt numeric", 200*math.pi,
      central(lambda t: 4/3*math.pi*(5+2*t)**3, 0.0), tol=1e-4)

print(f"\nAll {checks} checks pass.")
