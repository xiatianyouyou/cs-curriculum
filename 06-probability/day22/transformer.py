"""Day22 Transformer block / Transformer结构 (Attention Is All You Need).
Residual + LayerNorm + position-wise FFN + sinusoidal positional encoding.
Pure numpy, forward pass only, every claim numerically checked."""
import numpy as np

def layer_norm(x, gamma=None, beta=None, eps=1e-5):
    """Normalize over the feature dim of EACH token (unlike BatchNorm over batch)."""
    mu = x.mean(axis=-1, keepdims=True)
    var = x.var(axis=-1, keepdims=True)
    y = (x - mu) / np.sqrt(var + eps)
    if gamma is not None:
        y = y * gamma + beta
    return y

def positional_encoding(n_pos, d_model):
    """PE(pos,2i)=sin(pos/10000^(2i/d)), PE(pos,2i+1)=cos(...).
    Relative shift by k is a linear map of PE(pos) -> attention can learn offsets."""
    pe = np.zeros((n_pos, d_model))
    pos = np.arange(n_pos)[:, None]
    div = np.exp(np.arange(0, d_model, 2) * (-np.log(10000.0) / d_model))
    pe[:, 0::2] = np.sin(pos * div)
    pe[:, 1::2] = np.cos(pos * div)
    return pe

def ffn(x, W1, b1, W2, b2):
    """Position-wise: same MLP applied to each token independently."""
    return np.maximum(0, x @ W1 + b1) @ W2 + b2

def attention(x, Wq, Wk, Wv):
    d_k = Wq.shape[1]
    Q, K, V = x @ Wq, x @ Wk, x @ Wv
    s = Q @ K.T / np.sqrt(d_k)
    s = s - s.max(axis=-1, keepdims=True)
    w = np.exp(s); w /= w.sum(axis=-1, keepdims=True)
    return w @ V, w

def encoder_block(x, p):
    """Post-LN (original paper): LN(x + Sublayer(x)) twice."""
    a, _ = attention(x, p["Wq"], p["Wk"], p["Wv"])
    x = layer_norm(x + a)
    x = layer_norm(x + ffn(x, p["W1"], p["b1"], p["W2"], p["b2"]))
    return x

def param_count(d_model=512, d_ff=2048, h=8):
    attn = 4 * (d_model * d_model + d_model)          # Q,K,V,O with bias
    ffn_p = (d_model * d_ff + d_ff) + (d_ff * d_model + d_model)
    ln = 2 * 2 * d_model                               # gamma+beta x2
    return attn, ffn_p, ln, attn + ffn_p + ln

def main():
    rng = np.random.default_rng(0)
    checks = []
    def ck(name, cond):
        checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)

    # LayerNorm: hand example [1,2,3] mean2 var2/3
    y = layer_norm(np.array([[1.0, 2.0, 3.0]]), eps=0.0)[0]
    print("LN[1,2,3]=", np.round(y, 4))
    ck("LN hand value", np.allclose(y, [-1.2247, 0, 1.2247], atol=1e-3))
    x = rng.normal(5, 3, size=(7, 64))
    yn = layer_norm(x)
    ck("LN mean~0 var~1 per token", np.allclose(yn.mean(-1), 0, atol=1e-6)
       and np.allclose(yn.var(-1), 1, atol=1e-4))
    # scale/shift invariance: LN(a*x+b)=LN(x) for a>0
    ck("LN scale-shift invariant", np.allclose(layer_norm(3 * x + 7), yn, atol=1e-5))

    # Positional encoding
    pe = positional_encoding(100, 512)
    ck("PE pos0 = [0,1,0,1...]", np.allclose(pe[0, 0::2], 0) and np.allclose(pe[0, 1::2], 1))
    ck("PE bounded [-1,1]", pe.min() >= -1 and pe.max() <= 1)
    ck("PE rows distinct", len({pe[i].tobytes() for i in range(100)}) == 100)
    # sin^2+cos^2=1 per pair -> each pair contributes 1, norm = sqrt(d/2)
    ck("PE norm sqrt(256)=16", np.allclose(np.linalg.norm(pe, axis=1), 16, atol=1e-6))
    # nearby positions more similar than far ones
    sim = pe @ pe.T / 512
    print(f"PE sim(0,1)={sim[0,1]:.3f} sim(0,50)={sim[0,50]:.3f}")
    ck("PE near > far similarity", sim[0, 1] > sim[0, 50])

    # Residual: zero sublayer -> identity path, gradient flows unchanged
    xx = rng.normal(size=(4, 16))
    ck("residual identity if sublayer 0", np.array_equal(xx + np.zeros_like(xx), xx))

    # FFN is position-wise: permuting tokens permutes outputs identically
    d, dff = 32, 64
    W1, b1 = rng.normal(size=(d, dff)) * .1, rng.normal(size=dff) * .1
    W2, b2 = rng.normal(size=(dff, d)) * .1, rng.normal(size=d) * .1
    xt = rng.normal(size=(5, d)); perm = [3, 0, 4, 1, 2]
    ck("FFN position-wise (perm equivariant)",
       np.allclose(ffn(xt[perm], W1, b1, W2, b2), ffn(xt, W1, b1, W2, b2)[perm]))

    # Full encoder block: shape preserved, stackable; PE breaks perm equivariance
    p = {"Wq": rng.normal(size=(d, d)) * .1, "Wk": rng.normal(size=(d, d)) * .1,
         "Wv": rng.normal(size=(d, d)) * .1, "W1": W1, "b1": b1, "W2": W2, "b2": b2}
    out = encoder_block(xt, p)
    ck("block shape preserved", out.shape == xt.shape)
    out2 = encoder_block(out, p)
    ck("blocks stack, finite", out2.shape == xt.shape and np.isfinite(out2).all())
    pe_small = positional_encoding(5, d)
    with_pe = encoder_block(xt + pe_small, p)
    perm_pe = encoder_block(xt[perm] + pe_small, p)
    ck("PE breaks permutation equivariance",
       not np.allclose(perm_pe, with_pe[perm], atol=1e-6))

    attn, ffn_p, ln, total = param_count()
    print(f"params d=512: attn={attn:,} ffn={ffn_p:,} ln={ln:,} block={total:,}")
    ck("FFN params 2,099,712", ffn_p == 512*2048+2048 + 2048*512+512 == 2099712)
    ck("attn params 1,050,624", attn == 4*(512*512+512) == 1050624)
    ck("FFN ~2/3 of block", 0.6 < ffn_p / total < 0.7)
    # original base: 6 enc + 6 dec blocks (dec has extra cross-attn), ~65M total w/ embeddings
    print(f"6 encoder blocks = {6*total:,}")

    passed = sum(c for _, c in checks)
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    main()
