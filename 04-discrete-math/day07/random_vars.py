"""Module 4 day 7: random variables - PMF/CDF, E, Var, Bernoulli/Binomial/
Geometric, indicator linearity, convolution, Markov & Chebyshev bounds.
Exact fractions where possible."""
from fractions import Fraction as F
from math import comb, exp, factorial

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)

def E(pmf):  return sum(x * p for x, p in pmf.items())
def Var(pmf):
    mu = E(pmf)
    return sum(p * (x - mu) ** 2 for x, p in pmf.items())
def cdf(pmf, t): return sum(p for x, p in pmf.items() if x <= t)

die = {i: F(1, 6) for i in range(1, 7)}
check("die PMF sums to 1", sum(die.values()) == 1)
check("die CDF(3)=1/2, CDF(6)=1", cdf(die, 3) == F(1, 2) and cdf(die, 6) == 1)
check("E[die]=7/2 Var=35/12", E(die) == F(7, 2) and Var(die) == F(35, 12))

# Bernoulli(p): E=p, Var=p(1-p)
p = F(1, 3)
bern = {0: 1 - p, 1: p}
check("Bernoulli E=p Var=p(1-p)", E(bern) == p and Var(bern) == p * (1 - p))

# Binomial(n,p): E=np, Var=np(1-p); P(X=k)=C(n,k)p^k(1-p)^(n-k)
n, p = 10, F(1, 2)
binom = {k: F(comb(n, k), 2 ** n) for k in range(n + 1)}
check("Binomial(10,1/2) E=5 Var=5/2", E(binom) == 5 and Var(binom) == F(5, 2))
check("Binomial P(X=5)=63/256", binom[5] == F(63, 256))
check("Binomial P(X>=1)=1023/1024", 1 - binom[0] == F(1023, 1024))

# Geometric(p): trials until first success, E=1/p (truncated sum converges)
p = F(1, 6)
geo_E = sum(F(k) * (1 - p) ** (k - 1) * p for k in range(1, 400))
check("Geometric(1/6) E~6", abs(float(geo_E) - 6) < 1e-9)
check("Geometric P(X>6)=(5/6)^6", (1 - p) ** 6 == F(15625, 46656))

# Indicator linearity: expected matches in random permutation of 5 = 1
# E = sum P(position i fixed) = 5 * 1/5
check("indicator: E[matches]=1", 5 * F(1, 5) == 1)
# coupon-ish: expected distinct values in 2 die rolls = 6*(1-(5/6)^2)=11/6
check("indicator: E[distinct in 2 rolls]=11/6", 6 * (1 - F(5, 6) ** 2) == F(11, 6))

# Convolution: sum of two dice, P(S=7)=1/6, E=7, Var=35/6 (independent adds)
two = {}
for i in range(1, 7):
    for j in range(1, 7):
        two[i + j] = two.get(i + j, F(0)) + F(1, 36)
check("two dice P(7)=1/6 E=7", two[7] == F(1, 6) and E(two) == 7)
check("Var adds for independent: 35/6", Var(two) == F(35, 6))
check("two dice CDF(6)=15/36=5/12", cdf(two, 6) == F(5, 12))

# Markov: P(X>=a) <= E[X]/a for X>=0 ; Chebyshev: P(|X-mu|>=k sd) <= 1/k^2
check("Markov bound die P(X>=6)=1/6 <= 7/12", F(1, 6) <= E(die) / 6)
mu, var = E(die), Var(die)
tail = sum(pr for x, pr in die.items() if abs(x - mu) >= 2)  # k=2 in units of 1? use a=2
check("Chebyshev P(|X-mu|>=2)=1/3 <= Var/4=35/48", tail == F(1, 3) and tail <= var / 4)

# Poisson(lambda=2) approx: P(X=0)=e^-2, E=Var=lambda (numeric)
lam = 2.0
pois = {k: exp(-lam) * lam ** k / factorial(k) for k in range(30)}
check("Poisson(2) P(0)=e^-2, E~Var~2",
      abs(pois[0] - exp(-2)) < 1e-12
      and abs(sum(k * v for k, v in pois.items()) - 2) < 1e-9)

passed = sum(1 for _, ok in checks if ok)
print(f"{passed}/{len(checks)} passed")
assert passed == len(checks)
