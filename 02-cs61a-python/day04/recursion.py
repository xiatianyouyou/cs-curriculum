"""Day 4: Composing Programs 1.7 recursive functions.

A recursive function calls itself on a simpler input, with base cases that
stop the recursion. Key ideas: trust the recursive call (recursive leap of
faith), tree recursion vs linear recursion, mutual recursion, and why naive
tree recursion (fib) explodes while memoized/iterative versions do not.
"""
from functools import lru_cache

# --- Linear recursion: sum digits, factorial, countdown structure ---------
def sum_digits(n):
    """Sum of decimal digits. Base: single digit. Step: last + rest."""
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

def fact(n):
    return 1 if n == 0 else n * fact(n - 1)

def fact_iter(n, acc=1):
    """Tail-style with accumulator: same answer, constant extra state."""
    return acc if n == 0 else fact_iter(n - 1, acc * n)

# --- Tree recursion: Fibonacci, naive vs memoized vs iterative ------------
calls = 0
def fib_naive(n):
    global calls
    calls += 1
    return n if n < 2 else fib_naive(n - 1) + fib_naive(n - 2)

@lru_cache(maxsize=None)
def fib_memo(n):
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# --- Mutual recursion: Luhn check digit (CP 1.7 example pattern) ----------
def luhn_sum(n):
    """Sum of digits with every second digit (from right, starting with the
    second-to-last) doubled-and-digit-summed. Mutual recursion between
    luhn_sum (plain) and luhn_sum_double (doubled)."""
    if n < 10:
        return n
    return luhn_sum_double(n // 10) + n % 10

def luhn_sum_double(n):
    last = n % 10
    doubled = sum_digits(2 * last)   # reuse: digit-sum of 2*last
    if n < 10:
        return doubled
    return luhn_sum(n // 10) + doubled

def luhn_valid(n):
    return luhn_sum(n) % 10 == 0

# --- Recursion on structure: count partitions (CP 1.7) ----------------------
def count_partitions(n, m):
    """Ways to write n as a sum of integers <= m (order disregarded).
    Either use at least one m, or use none."""
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    return count_partitions(n - m, m) + count_partitions(n, m - 1)

# --- Higher-order + recursion: cascade / inverse cascade (CP exercises) ----
def cascade(n):
    """Print n, n//10, ..., then back up. Recursion does the 'back up' free:
    the second print runs after the recursive call returns."""
    out = []
    def go(k):
        out.append(k)
        if k >= 10:
            go(k // 10)
            out.append(k)
    go(n)
    return out

checks = 0
def check(name, got, want):
    global checks
    checks += 1
    ok = got == want
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got} want {want}")
    assert ok, name

check("sum_digits(738)", sum_digits(738), 18)
check("sum_digits(0)", sum_digits(0), 0)
check("fact(6)", fact(6), 720)
check("fact_iter(6)", fact_iter(6), 720)
check("fib values agree", [fib_memo(i) for i in range(11)],
      [fib_iter(i) for i in range(11)])
check("fib(10)", fib_iter(10), 55)
calls = 0
check("fib_naive(15)", fib_naive(15), 610)
print(f"      fib_naive(15) took {calls} calls (tree recursion repeats work)")
check("fib_naive calls > 1000", calls > 1000, True)
check("fib_memo(50)", fib_memo(50), 12586269025)
# Classic Luhn examples: 79927398713 is the Wikipedia valid example.
check("luhn valid 79927398713", luhn_valid(79927398713), True)
check("luhn invalid 79927398710", luhn_valid(79927398710), False)
check("count_partitions(6,4)", count_partitions(6, 4), 9)
check("count_partitions(5,5)=p(5)", count_partitions(5, 5), 7)
check("cascade(123)", cascade(123), [123, 12, 1, 12, 123])
check("cascade(7)", cascade(7), [7])

print(f"\nAll {checks} checks pass.")
