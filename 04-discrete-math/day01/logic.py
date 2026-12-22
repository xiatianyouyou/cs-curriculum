"""Module 4 Day 1: propositional logic — truth tables, equivalence, inference."""
from itertools import product

def implies(p, q): return (not p) or q
def iff(p, q): return p == q

checks = []
def check(name, cond): checks.append((name, bool(cond)))

vals = list(product([False, True], repeat=2))
# De Morgan both laws
check("de_morgan_and", all((not (p and q)) == ((not p) or (not q)) for p, q in vals))
check("de_morgan_or", all((not (p or q)) == ((not p) and (not q)) for p, q in vals))
# Contrapositive, implication as disjunction
check("contrapositive", all(implies(p, q) == implies(not q, not p) for p, q in vals))
check("implies_as_or", all(implies(p, q) == ((not p) or q) for p, q in vals))
# Modus ponens / modus tollens are tautologies
check("modus_ponens", all(implies(p and implies(p, q), q) for p, q in vals))
check("modus_tollens", all(implies((not q) and implies(p, q), not p) for p, q in vals))
# Converse is NOT equivalent (counterexample p=F,q=T)
check("converse_differs", any(implies(p, q) != implies(q, p) for p, q in vals))
# Biconditional = both directions
check("iff_both", all(iff(p, q) == (implies(p, q) and implies(q, p)) for p, q in vals))
# Distribution, absorption
check("distribute", all((p and (q or r)) == ((p and q) or (p and r))
                         for p, q, r in product([False, True], repeat=3)))
check("absorption", all((p or (p and q)) == p for p, q in vals))
# Tautology / contradiction
check("excluded_middle", all(p or (not p) for p in (False, True)))
check("contradiction", all(not (p and (not p)) for p in (False, True)))

for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'} {name}")
    assert ok, name
print(f"logic: {sum(ok for _, ok in checks)}/{len(checks)} passed")
