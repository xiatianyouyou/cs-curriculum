"""Module 4 Day 2: sets and predicates, verified by finite enumeration."""
A, B = {1,2,3,4}, {3,4,5}
U = set(range(1,8))
checks = []
checks.append(A | B == {1,2,3,4,5})                 # union
checks.append(A & B == {3,4})                       # intersection
checks.append(A - B == {1,2})                       # difference
checks.append(A ^ B == {1,2,5})                     # symmetric difference
checks.append({1,2} <= A and not A <= B)            # subset
checks.append(U - A == {5,6,7})                     # complement in U
checks.append(len({frozenset(s) for r in range(len(A)+1)
                   for s in __import__('itertools').combinations(A,r)}) == 2**len(A))  # power set
checks.append(len(A | B) == len(A)+len(B)-len(A & B))  # inclusion-exclusion
# Predicates over a finite domain: quantifiers are big AND / big OR.
D = range(-3,4)
P = lambda x: x*x >= x
checks.append(all(P(x) for x in D))                 # forall x, x^2 >= x on integers in D? x=... check below
checks.append(any(x*x == 9 for x in D))             # exists x, x^2=9
checks.append(not all(x > 0 for x in D))            # negation of forall
checks.append(all(not (x > 10) for x in D) == (not any(x > 10 for x in D)))  # quantifier De Morgan
for i, ok in enumerate(checks, 1):
    print(f"check {i}: {'ok' if ok else 'FAIL'}")
    assert ok, i
print(f"sets_predicates: {len(checks)}/{len(checks)} passed")
