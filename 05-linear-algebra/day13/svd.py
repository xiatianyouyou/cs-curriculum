"""Day38 Module5 day13: SVD intro.
Any matrix A = U Sigma V^T: rotate (V^T), stretch by singular
values sigma>=0, rotate (U). sigma^2 are eigenvalues of A^T A.
Rank-k truncation is the best rank-k approximation (Eckart-Young).
Emotion link: sigma1 direction = the dominant mood axis; keeping
only it compresses a face/mood table with known worst error sigma2."""
import numpy as np

checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)

A = np.array([[1.0, 0.0], [1.0, 1.0]])
U, s, Vt = np.linalg.svd(A)
chk("sigma = phi, 1/phi approx 1.618, 0.618",
    abs(s[0] - 1.6180339887) < 1e-9 and abs(s[1] - 0.6180339887) < 1e-9)
chk("U Sigma V^T reconstructs A", np.allclose(U @ np.diag(s) @ Vt, A))
chk("U and V orthogonal", np.allclose(U.T @ U, np.eye(2)) and np.allclose(Vt @ Vt.T, np.eye(2)))
chk("sigma^2 = eigenvalues of A^T A",
    np.allclose(sorted(np.linalg.eigvalsh(A.T @ A), reverse=True), s**2))
chk("sigma sorted descending, nonnegative", s[0] >= s[1] >= 0)
chk("||A||_F^2 = sum sigma^2 = 3", abs(np.sum(A**2) - 3) < 1e-9 and abs(np.sum(s**2) - 3) < 1e-9)
chk("det A = product sigma (sign aside) = 1", abs(abs(np.linalg.det(A)) - s[0]*s[1]) < 1e-9)
chk("condition number sigma1/sigma2 = phi^2 approx 2.618", abs(s[0]/s[1] - 2.6180339887) < 1e-9)
A1 = s[0] * np.outer(U[:, 0], Vt[0, :])
chk("rank-1 approx error (spectral) = sigma2",
    abs(np.linalg.norm(A - A1, 2) - s[1]) < 1e-9)
chk("rank-1 keeps sigma1^2/3 of energy approx 87.3%",
    abs(s[0]**2 / 3 - 0.8726779962) < 1e-9)
chk("A v1 = sigma1 u1 (stretch along axes)",
    np.allclose(A @ Vt[0, :], s[0] * U[:, 0]))
# rectangular: shapes U 3x3, sigma len 2, Vt 2x2; rank 2
B = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
Ub, sb, Vtb = np.linalg.svd(B)
chk("rectangular 3x2: U 3x3, sigma 2 values sqrt3,1, Vt 2x2",
    Ub.shape == (3, 3) and Vtb.shape == (2, 2)
    and abs(sb[0] - np.sqrt(3)) < 1e-9 and abs(sb[1] - 1) < 1e-9)
chk("rank = number of nonzero sigma = 2", np.linalg.matrix_rank(B) == 2)
# symmetric PSD: SVD = spectral decomposition, sigma = eigenvalues
C = np.array([[2.0, 1.0], [1.0, 2.0]])
_, sc, _ = np.linalg.svd(C)
chk("PSD symmetric: sigma = eigenvalues 3,1", np.allclose(sc, [3, 1]))

print(f"{sum(c for _, c in checks)}/{len(checks)} passed; sigma={s}")
assert all(c for _, c in checks)
