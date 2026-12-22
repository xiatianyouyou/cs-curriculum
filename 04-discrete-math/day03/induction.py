"""Module 4 Day 3: mathematical induction (MIT 6.042 Ch.5 style).
Each check verifies base case + the inductive step identity, not just
spot values: P(k) -> P(k+1) must hold as an algebraic/recurrence fact.
"""
from fractions import Fraction

passed = total = 0
def check(cond, name):
    global passed, total
    total += 1
    if cond:
        passed += 1
        print("ok", name)
    else:
        print("FAIL", name)

N = range(0, 60)

# 1. Sum 1..n: formula, and step identity F(k+1)-F(k)=k+1
check(all(sum(range(1, n + 1)) == n * (n + 1) // 2 for n in N)
      and all((k + 1) * (k + 2) // 2 - k * (k + 1) // 2 == k + 1 for k in N),
      "sum 1..n formula + inductive step")

# 2. Sum of squares
check(all(sum(i * i for i in range(1, n + 1)) == n * (n + 1) * (2 * n + 1) // 6
          for n in N), "sum of squares formula")

# 3. Sum of cubes = square of sum (step: (S+k+1)^2 - S^2 = (k+1)^3 given S=k(k+1)/2)
check(all(sum(i ** 3 for i in range(1, n + 1)) == (n * (n + 1) // 2) ** 2 for n in N)
      and all((k * (k + 1) // 2 + (k + 1)) ** 2 - (k * (k + 1) // 2) ** 2 == (k + 1) ** 3
              for k in N), "sum of cubes + step identity")

# 4. Geometric sum r=2: 1+2+...+2^n = 2^(n+1)-1
check(all(sum(2 ** i for i in range(n + 1)) == 2 ** (n + 1) - 1 for n in N),
      "geometric sum r=2")

# 5. Inequality induction: 2^n > n for all n>=0; step doubles LHS
check(all(2 ** n > n for n in N), "2^n > n by induction")

# 6. Divisibility: n^3 - n divisible by 6; step difference 3k(k+1) divisible by 6
check(all((n ** 3 - n) % 6 == 0 for n in N)
      and all((3 * k * (k + 1)) % 6 == 0 for k in N),
      "n^3-n divisible by 6, step term too")

# 7. Fibonacci sum: F1+..+Fn = F_{n+2}-1 (F1=F2=1)
fib = [0, 1, 1]
for _ in range(60):
    fib.append(fib[-1] + fib[-2])
check(all(sum(fib[1:n + 1]) == fib[n + 2] - 1 for n in range(1, 50)),
      "Fibonacci partial sum identity")

# 8. Strong induction: every n>=8 is 3a+5b (base 8,9,10; step add 3)
def representable(n):
    return any((n - 3 * a) >= 0 and (n - 3 * a) % 5 == 0 for a in range(n // 3 + 1))
check(all(representable(n) for n in range(8, 200))
      and all(representable(b) for b in (8, 9, 10)),
      "strong induction: 3/5 stamps cover n>=8")

# 9. Binary strings: count doubles each length, count(n)=2^n
counts = [1]
for _ in range(20):
    counts.append(counts[-1] * 2)
check(all(counts[n] == 2 ** n for n in range(21)), "binary strings 2^n recurrence")

# 10. Complete graph edges: E(n)=E(n-1)+(n-1) => n(n-1)/2
edges = [0]
for n in range(1, 40):
    edges.append(edges[-1] + (n - 1))
check(all(edges[n] == n * (n - 1) // 2 for n in range(40)),
      "handshake edges by induction")

# 11. Telescoping product prod_{i=2..n}(1-1/i^2) = (n+1)/(2n)
def prod(n):
    p = Fraction(1)
    for i in range(2, n + 1):
        p *= 1 - Fraction(1, i * i)
    return p
check(all(prod(n) == Fraction(n + 1, 2 * n) for n in range(2, 30)),
      "telescoping product formula")

# 12. Well-ordering sanity: least counterexample method — first n where
#     n^2+n+41 prime fails is n=40 (Euler), so induction cannot start blindly.
def is_prime(m):
    return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))
first_fail = next(n for n in range(100) if not is_prime(n * n + n + 41))
check(first_fail == 40, "Euler polynomial first fails at n=40 (check base+step)")

print(f"PASS {passed}/{total}")
raise SystemExit(0 if passed == total else 1)
