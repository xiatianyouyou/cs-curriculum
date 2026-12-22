"""Day 6: probability intro. Exact fractions, no floats where avoidable."""
from fractions import Fraction
from itertools import product

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name)

dice = list(product(range(1, 7), repeat=2))
check("sample space 36", len(dice) == 36)
p7 = Fraction(sum(a + b == 7 for a, b in dice), 36)
check("P(sum=7)=1/6", p7 == Fraction(1, 6))
check("P(sum!=7)=5/6 complement", 1 - p7 == Fraction(5, 6))
# conditional: given first die is 3, P(sum=7)=1/6 (second must be 4)
sub = [(a, b) for a, b in dice if a == 3]
check("P(sum7|first3)=1/6", Fraction(sum(a + b == 7 for a, b in sub), len(sub)) == Fraction(1, 6))
# union: P(A or B)=P(A)+P(B)-P(A and B); A=sum7, B=doubles, disjoint here
p_double = Fraction(6, 36)
check("P(sum7 or doubles)=1/3", p7 + p_double == Fraction(1, 3))
# independence: two coins, P(HH)=1/2*1/2
check("P(HH)=1/4 independent", Fraction(1, 2) * Fraction(1, 2) == Fraction(1, 4))
# expectation of one die = 7/2, variance = E[X^2]-E[X]^2 = 91/6-49/4=35/12
ex = sum(Fraction(i, 6) for i in range(1, 7))
ex2 = sum(Fraction(i * i, 6) for i in range(1, 7))
check("E[die]=7/2", ex == Fraction(7, 2))
check("Var[die]=35/12", ex2 - ex * ex == Fraction(35, 12))
# Bayes: disease 1%, test sens 99%, false-pos 5% -> P(disease|+) = .0099/(.0099+.0495)=1/6
p_d, sens, fp = Fraction(1, 100), Fraction(99, 100), Fraction(5, 100)
post = sens * p_d / (sens * p_d + fp * (1 - p_d))
check("Bayes posterior=1/6 (base rate bites)", post == Fraction(1, 6))
# birthday: 23 people, P(no match) exact product < 1/2
p_nomatch = Fraction(1)
for i in range(23):
    p_nomatch *= Fraction(365 - i, 365)
check("birthday 23: P(match)>1/2", 1 - p_nomatch > Fraction(1, 2))
check("birthday 22: P(match)<1/2", 1 - p_nomatch / Fraction(365 - 22, 365) < Fraction(1, 2))
# linearity: E[sum of two dice]=7 without distribution
check("E[two dice]=7 linearity", 2 * ex == 7)

passed = sum(c for _, c in checks)
print(f"{passed}/{len(checks)} passed")
assert passed == len(checks)
