"""Day 8: LLN/CLT intuition + Module 4 checkpoint. Deterministic seed."""
import math, random
from fractions import Fraction
from math import comb

checks = []
def ck(name, cond):
    checks.append((name, bool(cond))); assert cond, name

rng = random.Random(42)
# LLN: fair-coin sample mean -> 1/2; Var(mean)=p(1-p)/n shrinks as 1/n
means = {}
for n in (100, 1000, 10000, 100000):
    means[n] = sum(rng.randint(0, 1) for _ in range(n)) / n
ck("lln n=100k within 0.01", abs(means[100000] - 0.5) < 0.01)
ck("var(mean) formula", Fraction(1, 4) / 10000 == Fraction(1, 40000))
ck("sd(mean) shrinks sqrt", abs(math.sqrt(0.25/10000) - 0.005) < 1e-12)
# Chebyshev for mean: P(|mean-p|>=0.05) <= Var/0.05^2, n=10000 -> 0.01
ck("chebyshev mean bound", Fraction(1, 40000) / Fraction(1, 400) == Fraction(1, 100))
# CLT: sum of 30 dice, mean 105, var 30*35/12=87.5; P(sum<=90) approx Phi((90.5-105)/sd)
sd = math.sqrt(87.5)
phi = 0.5 * (1 + math.erf(((90.5 - 105) / sd) / math.sqrt(2)))
trials = 20000
hits = sum(1 for _ in range(trials) if sum(rng.randint(1, 6) for _ in range(30)) <= 90)
ck("clt approx vs sim within 0.02", abs(hits / trials - phi) < 0.02)
ck("clt z negative tail small", 0.03 < phi < 0.09)
# Standardizing: Z=(S-n*mu)/(sqrt(n)*sigma) has mean 0 var 1 (algebra check)
ck("standardize var", Fraction(30) * Fraction(35, 12) / Fraction(175, 2) == 1)

# --- Module 4 checkpoint (mixed review) ---
ck("induction sum 1..100", sum(range(1, 101)) == 100 * 101 // 2)
ck("counting C(10,3)", comb(10, 3) == 120)
ck("pigeonhole ceil", -(-13 // 4) == 4)
ck("bayes 1% base", Fraction(99, 100) * Fraction(1, 100) /
   (Fraction(99, 100) * Fraction(1, 100) + Fraction(5, 100) * Fraction(99, 100)) == Fraction(1, 6))
ck("binomial P(X=5) n=10 p=1/2", Fraction(comb(10, 5), 2**10) == Fraction(63, 256))
ck("graph handshaking", sum([2, 2, 2, 2]) == 2 * 4)  # C4
ck("indicator fixed points E=1", 5 * Fraction(1, 5) == 1)
ck("geometric E=1/p", Fraction(1, 1) / Fraction(1, 6) == 6)

print("means", {n: round(m, 4) for n, m in means.items()})
print(f"CLT phi={phi:.4f} sim={hits/trials:.4f}")
print(f"{sum(c for _, c in checks)}/{len(checks)} checks passed")
