"""CS61A / Composing Programs 1.2-1.3: elements of programming,
names & environment, defining new functions. Pure functions + tests.
"""
from operator import add, mul
import math

# --- 1.3 defining new functions: compound operations named as units ---
def square(x):
    return mul(x, x)

def cube(x):
    return mul(x, square(x))

def sum_squares(x, y):
    return add(square(x), square(y))

def area(radius):
    return math.pi * square(radius)

def area_between(r_outer, r_inner):
    """Annulus area: reuse `area` as a building block (abstraction)."""
    return area(r_outer) - area(r_inner)

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def distance(x1, y1, x2, y2):
    return math.sqrt(sum_squares(x2 - x1, y2 - y1))

def average(a, b):
    return (a + b) / 2

def percent_difference(old, new):
    """Relative change; guard the zero base explicitly instead of crashing."""
    if old == 0:
        raise ValueError("percent_difference: base value is zero")
    return (new - old) / old * 100

# --- names & environment demo: rebinding a name does not change old values ---
def rebinding_demo():
    radius = 10
    a1 = area(radius)          # uses radius=10
    radius = 20                # rebinds the name; a1 keeps its old value
    a2 = area(radius)          # uses radius=20
    return a1, a2

# --- pure vs non-pure: print returns None and has a side effect ---
def pure_square(x):
    return x * x

def nonpure_square(x):
    print(x * x)               # side effect; returns None implicitly

if __name__ == "__main__":
    checks = []
    def check(name, got, want, tol=1e-9):
        ok = abs(got - want) < tol
        checks.append(ok)
        print(f"{'PASS' if ok else 'FAIL'} {name}: got={got} want={want}")
        assert ok, name

    check("square(5)", square(5), 25)
    check("cube(3)", cube(3), 27)
    check("sum_squares(3,4)", sum_squares(3, 4), 25)
    check("area(1)=pi", area(1), math.pi)
    check("area_between(2,1)=3pi", area_between(2, 1), 3 * math.pi)
    check("212F=100C", fahrenheit_to_celsius(212), 100)
    check("32F=0C", fahrenheit_to_celsius(32), 0)
    check("round trip 37C", fahrenheit_to_celsius(celsius_to_fahrenheit(37)), 37)
    check("distance 3-4-5", distance(0, 0, 3, 4), 5)
    check("average(2,4)", average(2, 4), 3)
    check("percent +25%", percent_difference(80, 100), 25)
    a1, a2 = rebinding_demo()
    check("rebinding a1=100pi", a1, 100 * math.pi)
    check("rebinding a2=400pi (4x, area scales as r^2)", a2, 400 * math.pi)
    assert pure_square(4) == 16
    assert nonpure_square(4) is None, "print-based function must return None"
    print("PASS pure returns 16; non-pure prints 16 and returns None")
    try:
        percent_difference(0, 5)
        raise AssertionError("zero base should raise")
    except ValueError:
        print("PASS percent_difference(0,5) raises ValueError")
    print(f"\nAll {len(checks) + 2} CS61A day-01 checks passed.")
