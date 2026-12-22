"""Day30 Module6: conditional expectation, total probability/expectation, Bayes. Exact fractions."""
from fractions import Fraction as F

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

# Joint table P(X=x,Y=y): X=positive-word flag, Y=calm group flag
P = {(0, 0): F(1, 8), (1, 0): F(1, 8), (0, 1): F(1, 4), (1, 1): F(1, 2)}
chk("joint sums to 1", sum(P.values()) == 1)
pY = {y: sum(p for (x, yy), p in P.items() if yy == y) for y in (0, 1)}
pX = {x: sum(p for (xx, y), p in P.items() if xx == x) for x in (0, 1)}
chk("marginals Y", pY == {0: F(1, 4), 1: F(3, 4)})
chk("marginal X1=5/8", pX[1] == F(5, 8))
# Conditional expectation E[X|Y=y]
cond_exp = {y: sum(x * P[(x, y)] for x in (0, 1)) / pY[y] for y in (0, 1)}
chk("E[X|Y=0]=1/2", cond_exp[0] == F(1, 2))
chk("E[X|Y=1]=2/3", cond_exp[1] == F(2, 3))
# Law of total expectation
EX = sum(x * pX[x] for x in (0, 1))
chk("total expectation", sum(cond_exp[y] * pY[y] for y in (0, 1)) == EX == F(5, 8))
# Bayes on the table: P(Y=1|X=1) = P(1,1)/P(X=1) = (1/2)/(5/8)=4/5
chk("Bayes table 4/5", P[(1, 1)] / pX[1] == F(4, 5))
# Total probability: P(X=1)=P(X=1|Y=0)P(Y=0)+P(X=1|Y=1)P(Y=1)
chk("total probability", F(1, 2) * F(1, 4) + F(2, 3) * F(3, 4) == F(5, 8))

# Screening Bayes: prior 1/100, sensitivity 9/10, false-positive 1/20
prior, sens, fpr = F(1, 100), F(9, 10), F(1, 20)
post = sens * prior / (sens * prior + fpr * (1 - prior))
chk("screening posterior 2/13", post == F(2, 13))
# Odds form: prior odds 1/99, likelihood ratio (9/10)/(1/20)=18, posterior odds 18/99=2/11
chk("odds form", F(1, 99) * 18 == F(2, 11) and F(2, 11) / (1 + F(2, 11)) == post)
# Higher prior 1/10 -> posterior rises: (9/100)/(9/100+9/200)=2/3
prior2 = F(1, 10)
chk("higher prior posterior 2/3", sens * prior2 / (sens * prior2 + fpr * (1 - prior2)) == F(2, 3))
# Emotion sync: seeing positive words raises calm belief 3/4 -> 4/5
chk("emotion belief update", pY[1] == F(3, 4) and P[(1, 1)] / pX[1] > pY[1])

for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
