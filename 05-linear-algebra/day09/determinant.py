"""Day34 模块5 行列式入门: det as signed area/volume scaling.
Exact Fraction arithmetic, self-checks."""
from fractions import Fraction as F

def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    total = F(0)
    for j in range(n):
        minor = [[M[i][k] for k in range(n) if k != j] for i in range(1, n)]
        total += ((-1) ** j) * M[0][j] * det(minor)
    return total

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

A = [[F(2), F(1)], [F(3), F(4)]]          # det = 8-3 = 5
B = [[F(1), F(2)], [F(0), F(3)]]          # det = 3
T = [[F(2), F(9), F(7)], [F(0), F(3), F(5)], [F(0), F(0), F(-4)]]  # det=-24
S = [[F(1), F(2)], [F(2), F(4)]]          # rows proportional -> singular

checks = []
checks.append(("2x2 det ad-bc", det(A) == 5))
checks.append(("triangular det = diagonal product", det(T) == -24))
checks.append(("singular det = 0", det(S) == 0))
checks.append(("row swap flips sign", det([A[1], A[0]]) == -5))
checks.append(("row += k*other row unchanged",
               det([[A[0][0] + 3 * A[1][0], A[0][1] + 3 * A[1][1]], A[1]]) == 5))
checks.append(("scale one row by k scales det by k",
               det([[4 * A[0][0], 4 * A[0][1]], A[1]]) == 20))
checks.append(("det(AB) = detA detB", det(matmul(A, B)) == det(A) * det(B) == 15))
checks.append(("det(A^T) = detA",
               det([[A[0][0], A[1][0]], [A[0][1], A[1][1]]]) == 5))
checks.append(("identity det = 1", det([[F(1), F(0)], [F(0), F(1)]]) == 1))
# inverse formula A^-1 = 1/det [[d,-b],[-c,a]]; verify A A^-1 = I
inv = [[A[1][1] / 5, -A[0][1] / 5], [-A[1][0] / 5, A[0][0] / 5]]
checks.append(("A A^-1 = I via 1/det formula",
               matmul(A, inv) == [[F(1), F(0)], [F(0), F(1)]]))
# area: parallelogram spanned by columns (2,3),(1,4) has area |det| = 5;
# unit square corners mapped by A form a parallelogram of same area
checks.append(("column parallelogram area = |det|", abs(det(A)) == 5))
# emotion sync: two emotion feature vectors (calm,joy) samples; det=0 means
# they point the same direction -> second sample adds no new direction
e1, e2 = [F(2), F(4)], [F(1), F(2)]
checks.append(("collinear emotion vectors det=0",
               det([[e1[0], e2[0]], [e1[1], e2[1]]]) == 0))

for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
