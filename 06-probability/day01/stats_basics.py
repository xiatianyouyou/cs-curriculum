"""Module 6 Day 1: probability & statistics opening.
Descriptive stats (mean/median/variance), conditional probability,
Bayes, binomial, expectation. Exact Fractions where possible.
Bridge from module 4: LLN said the mean settles; here we measure spread.
"""
from fractions import Fraction as F
from math import comb, sqrt

def mean(xs):
    return F(sum(xs), len(xs))

def median(xs):
    s = sorted(xs)
    n = len(s)
    return F(s[n // 2]) if n % 2 else F(s[n // 2 - 1] + s[n // 2], 2)

def pop_var(xs):
    m = mean(xs)
    return sum((F(x) - m) ** 2 for x in xs) / len(xs)

def sample_var(xs):
    m = mean(xs)
    return sum((F(x) - m) ** 2 for x in xs) / (len(xs) - 1)

def bayes(prior, like_pos, like_neg):
    """P(H|+) = P(+|H)P(H) / [P(+|H)P(H) + P(+|~H)P(~H)]"""
    num = like_pos * prior
    return num / (num + like_neg * (1 - prior))

def binom_pmf(n, k, p):
    return F(comb(n, k)) * p ** k * (1 - p) ** (n - k)

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))

data = [2, 4, 4, 4, 5, 5, 7, 9]  # classic textbook set
check("mean = 5", mean(data) == 5)
check("median = 4.5", median(data) == F(9, 2))
check("pop var = 4", pop_var(data) == 4)
check("pop std = 2", sqrt(float(pop_var(data))) == 2.0)
check("sample var = 32/7", sample_var(data) == F(32, 7))
check("sample var > pop var (Bessel)", sample_var(data) > pop_var(data))
check("median odd", median([3, 1, 2]) == 2)

# Conditional probability: P(A|B) = P(A and B)/P(B); two dice, sum=8 given first even
outcomes = [(a, b) for a in range(1, 7) for b in range(1, 7)]
cond = [o for o in outcomes if o[0] % 2 == 0]
fav = [o for o in cond if sum(o) == 8]
check("P(sum8 | first even) = 3/18 = 1/6", F(len(fav), len(cond)) == F(1, 6))

# Bayes base-rate: disease 1/1000, test 99% sens, 5% false positive
post = bayes(F(1, 1000), F(99, 100), F(5, 100))
check("Bayes posterior ~ 1.94%", abs(float(post) - 0.0194) < 0.001)
check("posterior << sensitivity (base rate matters)", post < F(1, 10))

# Binomial: 10 fair coins
check("P(exactly 5 heads) = 252/1024", binom_pmf(10, 5, F(1, 2)) == F(252, 1024))
check("pmf sums to 1", sum(binom_pmf(10, k, F(1, 3)) for k in range(11)) == 1)
check("E[Bin(10,1/3)] = 10/3",
      sum(k * binom_pmf(10, k, F(1, 3)) for k in range(11)) == F(10, 3))

# Expectation / variance of a die
die = [F(1, 6)] * 6
e = sum(F(k + 1) * die[k] for k in range(6))
var = sum((F(k + 1) - e) ** 2 * die[k] for k in range(6))
check("die E = 7/2", e == F(7, 2))
check("die Var = 35/12", var == F(35, 12))

# Sync with Xiaoyou's track: stats over a week of emotion scores
scores = [5, 5, 3, 8, 2, 5, 7]
check("emotion scores mean = 5", mean(scores) == 5)
check("emotion scores median = 5", median(scores) == 5)
check("emotion pop var = 26/7", pop_var(scores) == F(26, 7))

passed = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
print(f"{passed}/{len(checks)}")
assert passed == len(checks)
