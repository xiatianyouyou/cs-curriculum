"""Day 3: Composing Programs 1.6 higher-order functions.

Functions as arguments (summation abstraction), functions as return values
(make_adder, currying, compose), nested definitions + lexical scope,
Newton's method via improve/update, lambda, and a trace decorator.
"""

# --- Summation abstraction: one pattern, many sums -------------------------
def summation(n, term):
    """Sum term(1)+...+term(n). The pattern is abstracted; term varies."""
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total

def identity(x): return x
def cube(x): return x * x * x
def pi_term(x): return 8.0 / ((4 * x - 3) * (4 * x - 1))

# --- Functions as return values --------------------------------------------
def make_adder(n):
    """Nested def + lexical scope: returned function remembers n."""
    def adder(k):
        return k + n
    return adder

def compose1(f, g):
    return lambda x: f(g(x))

def curry2(f):
    """Turn f(x, y) into g(x)(y)."""
    return lambda x: lambda y: f(x, y)

# --- Newton's method via improve/update (general iterative improvement) ----
def improve(update, close, guess=1.0):
    while not close(guess):
        guess = update(guess)
    return guess

def approx_eq(x, y, tol=1e-12):
    return abs(x - y) < tol

def sqrt(a):
    def sqrt_update(x):
        return (x + a / x) / 2          # average of x and a/x (lexical a)
    def sqrt_close(x):
        return approx_eq(x * x, a)
    return improve(sqrt_update, sqrt_close)

def cube_root(a):
    def update(x):
        return (2 * x + a / (x * x)) / 3
    def close(x):
        return approx_eq(x ** 3, a)
    return improve(update, close)

# --- Decorator: higher-order function wrapping a function ------------------
def trace(fn):
    def wrapped(x):
        result = fn(x)
        print(f"  trace: {fn.__name__}({x}) -> {result}")
        return result
    return wrapped

@trace
def square(x):
    return x * x

# --- Checks ------------------------------------------------------------------
checks = []
def check(name, got, want, tol=None):
    ok = approx_eq(got, want, tol) if tol else got == want
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}: got={got} want={want}")

check("sum 1..10", summation(10, identity), 55)
check("sum cubes 1..5", summation(5, cube), 225)          # (5*6/2)^2
check("sum cubes formula n=10", summation(10, cube), (10 * 11 // 2) ** 2)
check("pi approx (1000 terms)", summation(1000, pi_term), 3.141592653589793, tol=1e-3)
check("make_adder(3)(4)", make_adder(3)(4), 7)
add10, add100 = make_adder(10), make_adder(100)          # independent frames
check("lexical scope independent", (add10(1), add100(1)), (11, 101))
check("compose1(square, make_adder(1))(3)", compose1(square, make_adder(1))(3), 16)
from operator import add
check("curry2(add)(2)(3)", curry2(add)(2)(3), 5)
check("lambda in summation (sum of squares 1..4)", summation(4, lambda x: x * x), 30)
check("sqrt(2)^2", sqrt(2) ** 2, 2.0, tol=1e-10)
check("sqrt(9)", sqrt(9), 3.0, tol=1e-10)
check("cube_root(27)", cube_root(27), 3.0, tol=1e-9)
check("cube_root(2)^3", cube_root(2) ** 3, 2.0, tol=1e-9)
print("decorator demo:")
check("traced square(6)", square(6), 36)

print(f"\n{sum(checks)}/{len(checks)} checks passed")
assert all(checks)
