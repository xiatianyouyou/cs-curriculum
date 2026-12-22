"""Module 5 Day 2: Gaussian elimination (MIT 18.06 Lec 2 style).
Exact rational arithmetic so every check is exact, no float fuzz.
Row ops do not change the solution set; elimination -> upper triangular,
then back substitution. A zero pivot column (after swaps) means singular.
"""
from fractions import Fraction as F

def solve(A, b):
    """Solve Ax=b exactly. Return list[Fraction] or None if singular."""
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None  # no pivot -> singular, no unique solution
        M[col], M[piv] = M[piv], M[col]  # row swap (permutation)
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [F(0)] * n
    for i in range(n - 1, -1, -1):  # back substitution
        s = M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / M[i][i]
    return x

def matvec(A, x):
    return [sum(F(A[i][j]) * x[j] for j in range(len(x))) for i in range(len(A))]

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))

# 1) Classic 18.06 example: 2x - y = 0, -x + 2y = 3  -> x=1, y=2
x = solve([[2, -1], [-1, 2]], [0, 3])
check("2x2 solution (1,2)", x == [F(1), F(2)])
check("2x2 residual Ax=b", matvec([[2, -1], [-1, 2]], x) == [F(0), F(3)])

# 2) 3x3 system, verify by plugging back
A3 = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
b3 = [8, -11, -3]
x3 = solve(A3, b3)
check("3x3 solution (2,3,-1)", x3 == [F(2), F(3), F(-1)])
check("3x3 residual", matvec(A3, x3) == [F(v) for v in b3])

# 3) Needs a row swap: zero in first pivot position
xs = solve([[0, 1], [1, 0]], [5, 7])
check("swap-needed solution (7,5)", xs == [F(7), F(5)])

# 4) Singular: second row = 2 * first row -> no unique solution
check("singular detected", solve([[1, 2], [2, 4]], [3, 6]) is None)
check("singular inconsistent also None", solve([[1, 2], [2, 4]], [3, 7]) is None)

# 5) Identity and diagonal sanity
check("identity", solve([[1, 0], [0, 1]], [4, -9]) == [F(4), F(-9)])
check("diagonal", solve([[2, 0], [0, 4]], [6, 8]) == [F(3), F(2)])

# 6) Fractional solution stays exact
xf = solve([[3, 1], [1, 2]], [9, 8])  # x=2, y=3
check("integer via fractions", xf == [F(2), F(3)])
xf2 = solve([[2, 0], [0, 2]], [1, 1])
check("half exact", xf2 == [F(1, 2), F(1, 2)])

# 7) Sync with Xiaoyou's affective-computing track: recover emotion
# weights w from three scored samples counts.w = score.
# samples: (3,1,1)->5, (1,3,0)->5, (0,1,3)->-5  => w=(2,1,-2)
C = [[3, 1, 1], [1, 3, 0], [0, 1, 3]]
w = solve(C, [5, 5, -5])
check("emotion weights recovered (2,1,-2)", w == [F(2), F(1), F(-2)])
check("weights reproduce scores", matvec(C, w) == [F(5), F(5), F(-5)])

# 8) Larger random-ish integer system with known solution
A4 = [[1, 2, 0, 1], [0, 3, 1, 2], [2, 0, 4, 1], [1, 1, 1, 5]]
xtrue = [F(1), F(-2), F(3), F(2)]
b4 = matvec(A4, xtrue)
check("4x4 round trip", solve(A4, b4) == xtrue)

passed = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
print(f"{passed}/{len(checks)}")
assert passed == len(checks)
