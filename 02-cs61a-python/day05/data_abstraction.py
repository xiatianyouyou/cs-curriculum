"""Day 5: Composing Programs 2.1-2.2 data abstraction / 数据抽象.

Rational numbers behind an abstraction barrier: user code only touches
rational()/numer()/denom(). The representation underneath is a functional
pair (closure dispatch), NOT a list/tuple - swapping it must not break
any operation written against the barrier. That is the whole point.
有理数藏在抽象屏障后：外部只用构造器/选择器。底层用函数式 pair（闭包分发），
换表示不影响屏障之上的运算——这正是数据抽象的意义。
"""
from math import gcd

checks = 0
def check(name, got, want):
    global checks
    ok = got == want
    checks += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}: got={got!r} want={want!r}")
    assert ok, name

# --- 2.2.2 Pairs: data from functions alone / 只用函数造数据 ---
def pair(x, y):
    def dispatch(m):
        if m == 0:
            return x
        elif m == 1:
            return y
        raise ValueError("message not 0/1")
    return dispatch

def select(p, i):
    return p(i)

p = pair(3, 4)
check("pair select 0", select(p, 0), 3)
check("pair select 1", select(p, 1), 4)

# --- 2.2.1 Rational numbers on top of pairs / 有理数 ---
def rational(n, d):
    if d == 0:
        raise ValueError("zero denominator")
    if d < 0:            # sign lives in numerator / 符号归分子
        n, d = -n, -d
    g = gcd(abs(n), d)
    return pair(n // g, d // g)   # always reduced / 构造时约分

def numer(x):
    return select(x, 0)

def denom(x):
    return select(x, 1)

# Everything below uses ONLY the barrier / 以下只用屏障接口
def add_rationals(x, y):
    return rational(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))

def mul_rationals(x, y):
    return rational(numer(x) * numer(y), denom(x) * denom(y))

def div_rationals(x, y):
    return rational(numer(x) * denom(y), denom(x) * numer(y))

def rationals_equal(x, y):
    return numer(x) * denom(y) == numer(y) * denom(x)

def str_rational(x):
    return f"{numer(x)}/{denom(x)}"

half = rational(1, 2)
third = rational(1, 3)
check("reduce 6/8", str_rational(rational(6, 8)), "3/4")
check("sign normalize 1/-2", str_rational(rational(1, -2)), "-1/2")
check("zero 0/5", str_rational(rational(0, 5)), "0/1")
check("1/2+1/3", str_rational(add_rationals(half, third)), "5/6")
check("1/2*1/3", str_rational(mul_rationals(half, third)), "1/6")
check("(1/2)/(1/3)", str_rational(div_rationals(half, third)), "3/2")
check("2/4 == 1/2", rationals_equal(rational(2, 4), half), True)
check("1/2 != 1/3", rationals_equal(half, third), False)
# Harmonic sum H4 = 1 + 1/2 + 1/3 + 1/4 = 25/12, exact (floats would drift)
h4 = rational(0, 1)
for k in range(1, 5):
    h4 = add_rationals(h4, rational(1, k))
check("H4 exact", str_rational(h4), "25/12")
try:
    rational(1, 0)
    check("zero denom raises", "no error", "ValueError")
except ValueError:
    check("zero denom raises", "ValueError", "ValueError")

# --- 2.2.3 Abstraction barrier proof / 屏障证明 ---
# Re-implement rational with a list representation; same operations,
# written once against numer/denom, must give identical results.
def rational_list(n, d):
    if d == 0:
        raise ValueError("zero denominator")
    if d < 0:
        n, d = -n, -d
    g = gcd(abs(n), d)
    return [n // g, d // g]

# Monkey-swap selectors to list version and rerun an operation:
saved = (numer, denom)
numer = lambda x: x[0]   # noqa: E731 - deliberate barrier swap demo
denom = lambda x: x[1]   # noqa: E731
check("list-repr 1/2+1/3 via same add", str_rational(
    rational_list(numer(rational_list(1, 2)) * denom(rational_list(1, 3))
                  + numer(rational_list(1, 3)) * denom(rational_list(1, 2)),
                  denom(rational_list(1, 2)) * denom(rational_list(1, 3)))), "5/6")
numer, denom = saved
check("barrier restored", str_rational(add_rationals(half, third)), "5/6")

# 2.2.4 Properties of data: closure property - pairs of pairs nest.
nested = pair(pair(1, 2), pair(3, 4))
check("nested pair", (select(select(nested, 0), 1), select(select(nested, 1), 0)), (2, 3))

print(f"\n{checks}/{checks} checks pass")
