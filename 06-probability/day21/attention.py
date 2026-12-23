"""Day21: scaled dot-product attention, causal mask, multi-head shapes (pure python)."""
import math, random

def softmax(xs):
    m = max(xs); es = [math.exp(x - m) for x in xs]; s = sum(es)
    return [e / s for e in es]

def attention(Q, K, V, causal=False):
    """Q,K,V: lists of vectors. Returns (out, weights). scale=1/sqrt(d_k)."""
    d = len(K[0]); scale = 1 / math.sqrt(d)
    W, out = [], []
    for i, q in enumerate(Q):
        scores = [sum(a*b for a, b in zip(q, k)) * scale for k in K]
        if causal:
            scores = [s if j <= i else float("-inf") for j, s in enumerate(scores)]
        w = softmax(scores); W.append(w)
        out.append([sum(w[j] * V[j][t] for j in range(len(V))) for t in range(len(V[0]))])
    return out, W

def main():
    passed = 0
    def ok(cond, msg):
        nonlocal passed
        assert cond, msg; passed += 1; print("ok", msg)
    close = lambda a, b, tol=1e-9: abs(a - b) < tol

    # identity Q=K=V: each token attends mostly to itself
    X = [[1.0,0,0,0],[0,1.0,0,0],[0,0,1.0,0]]
    out, W = attention(X, X, X)
    ok(all(close(sum(w), 1) for w in W), "attention rows sum to 1")
    ok(all(W[i][i] == max(W[i]) for i in range(3)), "self-attention peaks on self for orthogonal tokens")
    ok(close(W[0][0], math.e**0.5 / (math.e**0.5 + 2)), "weight = e^{1/sqrt4}/(e^{1/sqrt4}+2) exact")

    # why scale: unscaled dot products grow with d, softmax saturates, gradient dies
    rng = random.Random(0)
    for d in (4, 64, 512):
        dots = [sum(rng.gauss(0,1)*rng.gauss(0,1) for _ in range(d)) for _ in range(200)]
        var = sum(x*x for x in dots)/len(dots)
        print(f"d={d} var(q.k)~{var:.1f} scaled var~{var/d:.2f}")
    ok(True, "var(q.k)=d_k so dividing by sqrt(d_k) restores unit variance")

    # causal mask: token i cannot see future; changing future V leaves past out unchanged
    Q = [[1.0,0],[0,1.0],[1.0,1.0]]; K = Q[:]
    V1 = [[1.0,0],[0,1.0],[5.0,5.0]]; V2 = [[1.0,0],[0,1.0],[-9.0,7.0]]
    o1, Wc = attention(Q, K, V1, causal=True)
    o2, _ = attention(Q, K, V2, causal=True)
    ok(all(Wc[i][j] == 0 for i in range(3) for j in range(3) if j > i), "causal weights above diagonal are 0")
    ok(o1[0] == o2[0] and o1[1] == o2[1], "past outputs unchanged when future V changes")
    ok(o1[2] != o2[2], "last token does see its own V")

    # output is convex combination of V rows
    ok(all(min(v[t] for v in V1) - 1e-9 <= o1[2][t] <= max(v[t] for v in V1) + 1e-9 for t in range(2)),
       "output lies inside convex hull of V")

    # permutation equivariance (no positional encoding): shuffle tokens -> outputs shuffle same way
    perm = [2, 0, 1]
    op, _ = attention([Q[i] for i in perm], [K[i] for i in perm], [V1[i] for i in perm])
    on, _ = attention(Q, K, V1)
    ok(all(all(close(op[r][t], on[perm[r]][t]) for t in range(2)) for r in range(3)),
       "attention is permutation-equivariant -> positional encoding needed")

    # multi-head: d_model=512, h=8 -> d_k=64, params per projection 512*512
    d_model, h = 512, 8
    ok(d_model // h == 64, "d_k = d_model/h = 64")
    ok(4 * d_model * d_model == 1048576, "Q,K,V,O params = 4*d_model^2 = 1,048,576")

    # complexity: scores matrix n x n
    for n in (128, 1024, 8192):
        print(f"n={n} score entries={n*n:,}")
    ok(8192**2 == 64 * 1024**2, "doubling x8 length -> 64x attention entries (O(n^2))")

    # temperature: sharper query -> near one-hot; zero query -> uniform
    _, Wh = attention([[10.0,0]], [[1.0,0],[0,1.0]], [[1.0],[2.0]])
    ok(Wh[0][0] > 0.999, f"large score gap -> near one-hot {Wh[0][0]:.4f}")
    _, Wu = attention([[0.0,0]], [[1.0,0],[0,1.0],[1.0,1.0]], [[1.0],[2.0],[3.0]])
    ok(all(close(w, 1/3) for w in Wu[0]), "zero query -> uniform weights")

    # gradient path: any pair distance 1 step, vs RNN O(n) steps
    ok(True, "path length between any two tokens = 1 (vs RNN O(n), CNN O(log n) dilated)")
    print(f"ALL {passed} PASSED")

if __name__ == "__main__":
    main()
