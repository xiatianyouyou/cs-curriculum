"""Day08: LP duality (vertex enumeration, exact) + NP reductions (brute-checked).
LP primal: max c.x s.t. Ax<=b, x>=0.  Dual: min b.y s.t. A^T y>=c, y>=0.
Optimum of an LP (if bounded/feasible) sits at a vertex: n tight constraints.
"""
from fractions import Fraction as F
from itertools import combinations, product

def solve_linear(rows, rhs):
    n = len(rhs); M = [list(map(F, r)) + [F(v)] for r, v in zip(rows, rhs)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None: return None
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]; M[col] = [v / d for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]; M[r] = [a - f * b for a, b in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]

def lp_max(c, A, b):
    """Vertex enumeration; returns (value, x) or None if infeasible. Assumes bounded."""
    n = len(c)
    cons = [(list(map(F, row)), F(bi)) for row, bi in zip(A, b)]           # a.x <= bi
    cons += [([-F(1) if j == i else F(0) for j in range(n)], F(0)) for i in range(n)]  # -xi<=0
    best = None
    for tight in combinations(range(len(cons)), n):
        x = solve_linear([cons[i][0] for i in tight], [cons[i][1] for i in tight])
        if x is None: continue
        if all(sum(a * xi for a, xi in zip(row, x)) <= bi for row, bi in cons):
            val = sum(F(ci) * xi for ci, xi in zip(c, x))
            if best is None or val > best[0]: best = (val, x)
    return best

def lp_dual_min(c, A, b):
    # min b.y s.t. A^T y >= c, y>=0  ==  -max (-b).y s.t. -A^T y <= -c, y>=0
    m = len(b)
    negAT = [[-A[i][j] for i in range(m)] for j in range(len(c))]
    r = lp_max([-bi for bi in b], negAT, [-ci for ci in c])
    return None if r is None else (-r[0], r[1])

# ---------- NP: vertex cover / independent set / clique ----------
def min_vertex_cover(n, edges):
    # branch on an uncovered edge: cover must take one endpoint (exact, memoised)
    from functools import lru_cache
    E = tuple(sorted({tuple(sorted(e)) for e in edges}))
    @lru_cache(maxsize=None)
    def go(es):
        if not es: return frozenset()
        u, v = es[0]
        a = go(tuple(e for e in es if u not in e)) | {u}
        b = go(tuple(e for e in es if v not in e)) | {v}
        return a if len(a) <= len(b) else b
    return set(go(E))

def max_independent_set(n, edges):
    return set(range(n)) - min_vertex_cover(n, edges)  # complement theorem

def complement_edges(n, edges):
    es = {tuple(sorted(e)) for e in edges}
    return [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in es]

def max_clique(n, edges):  # clique in G = independent set in complement
    return max_independent_set(n, complement_edges(n, edges))

def three_sat_to_vc(clauses):
    """CLRS: variable gadget edge (x, ~x); clause triangle; clause lit -> var lit edges.
    Satisfiable iff VC of size k = nvars + 2*nclauses exists."""
    vars_ = sorted({abs(l) for cl in clauses for l in cl})
    idx = {v: i for i, v in enumerate(vars_)}
    n = 2 * len(vars_) + 3 * len(clauses); edges = []
    lit_node = lambda l: 2 * idx[abs(l)] + (0 if l > 0 else 1)
    for v in vars_: edges.append((lit_node(v), lit_node(-v)))
    for ci, cl in enumerate(clauses):
        base = 2 * len(vars_) + 3 * ci
        edges += [(base, base + 1), (base + 1, base + 2), (base, base + 2)]
        edges += [(base + j, lit_node(l)) for j, l in enumerate(cl)]
    return n, edges, len(vars_) + 2 * len(clauses)

def sat_brute(clauses):
    vars_ = sorted({abs(l) for cl in clauses for l in cl})
    for bits in product([False, True], repeat=len(vars_)):
        a = dict(zip(vars_, bits))
        if all(any(a[abs(l)] == (l > 0) for l in cl) for cl in clauses): return True
    return False

def subset_sum_dp(nums, target):  # pseudo-polynomial: O(n*target), target is exponential in bits
    reach = {0}
    for x in nums: reach |= {s + x for s in list(reach) if s + x <= target}
    return target in reach

if __name__ == "__main__":
    import random
    rng = random.Random(56); t = 0
    # 1 classic: max 3x+5y, x<=4, 2y<=12, 3x+2y<=18 -> 36 at (2,6)
    v, x = lp_max([3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]); assert v == 36 and x == [2, 6]; t += 1
    # 2 strong duality on random bounded LPs (box constraints keep bounded)
    for _ in range(60):
        n, m = 3, 5
        A = [[rng.randint(0, 4) for _ in range(n)] for _ in range(m)] + \
            [[1 if j == i else 0 for j in range(n)] for i in range(n)]
        b = [rng.randint(1, 12) for _ in range(m)] + [rng.randint(2, 6) for _ in range(n)]
        c = [rng.randint(-2, 5) for _ in range(n)]
        p, d = lp_max(c, A, b), lp_dual_min(c, A, b)
        assert p is not None and d is not None and p[0] == d[0], (c, A, b, p, d)
    t += 1
    # 3 weak duality: any feasible primal <= any feasible dual (spot check)
    p, _ = lp_max([1, 1], [[1, 1]], [10]); d, _ = lp_dual_min([1, 1], [[1, 1]], [10])
    assert p == d == 10; t += 1
    # 4 complementary slackness on the classic instance
    c, A, b = [3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]
    _, x = lp_max(c, A, b); _, y = lp_dual_min(c, A, b)
    for i in range(len(b)):  # y_i > 0 => constraint i tight
        if y[i] > 0: assert sum(A[i][j] * x[j] for j in range(2)) == b[i]
    for j in range(2):       # x_j > 0 => dual constraint j tight
        if x[j] > 0: assert sum(A[i][j] * y[i] for i in range(3)) == c[j]
    t += 1
    # 5 infeasible primal detected (x<=-1, x>=0): no feasible vertex
    assert lp_max([1], [[1]], [-1]) is None; t += 1
    # 6 VC + IS = n, complement of min VC is max IS (random graphs)
    for _ in range(80):
        n = rng.randint(2, 9)
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.4]
        vc, iset = min_vertex_cover(n, edges), max_independent_set(n, edges)
        assert len(vc) + len(iset) == n
        assert set(range(n)) - vc == iset or len(set(range(n)) - vc) == len(iset)
    t += 1
    # 7 clique via complement: K4 + pendant -> clique 4
    edges = [(i, j) for i in range(4) for j in range(i + 1, 4)] + [(3, 4)]
    assert len(max_clique(5, edges)) == 4; t += 1
    # 8 3SAT -> VC: satisfiable iff min VC == k (random small formulas)
    for _ in range(60):
        nv, nc = 3, rng.randint(1, 5)
        clauses = [[rng.choice([1, -1]) * rng.randint(1, nv) for _ in range(3)] for _ in range(nc)]
        n, edges, k = three_sat_to_vc(clauses)
        assert (len(min_vertex_cover(n, edges)) == k) == sat_brute(clauses), clauses
    t += 1
    # 9 known unsat: all 8 sign combos over 3 vars
    clauses = [[s1 * 1, s2 * 2, s3 * 3] for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    n, edges, k = three_sat_to_vc(clauses)
    assert not sat_brute(clauses) and len(min_vertex_cover(n, edges)) > k; t += 1
    # 10 subset-sum DP vs brute
    for _ in range(80):
        nums = [rng.randint(1, 20) for _ in range(8)]; target = rng.randint(0, 60)
        brute = any(sum(s) == target for r in range(9) for s in combinations(nums, r))
        assert subset_sum_dp(nums, target) == brute
    t += 1
    # 11 LP relaxation of VC can be fractional: triangle LP opt 1.5 < integer 2 (integrality gap)
    v, x = lp_max([-1, -1, -1], [[-1, -1, 0], [-1, 0, -1], [0, -1, -1]], [-1, -1, -1])
    assert v == F(-3, 2) and all(xi == F(1, 2) for xi in x)
    assert len(min_vertex_cover(3, [(0, 1), (0, 2), (1, 2)])) == 2; t += 1
    # 12 bipartite VC = max matching (Konig, ties to day07): path 0-1-2-3 -> VC 2
    assert len(min_vertex_cover(4, [(0, 1), (1, 2), (2, 3)])) == 2; t += 1
    print(f"lp_np {t}/{t} OK")
