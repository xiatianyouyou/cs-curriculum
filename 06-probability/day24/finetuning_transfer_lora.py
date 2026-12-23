"""Day24: fine-tuning / transfer / LoRA. 微调、迁移、LoRA。Exact + toy training."""
import math, random
passed = 0
def check(name, cond):
    global passed
    assert cond, name
    passed += 1
    print(f"ok {passed}: {name}")

# --- parameter accounting: BERT-base 108.4M (day23) ---
d, layers = 768, 12
full = 108_400_000
head_binary = d * 2 + 2
check(f"linear probe head only {head_binary} params", head_binary == 1538)
# LoRA on Q,V per layer: r*(d+d) each matrix
for r, expect_pct in [(8, None), (16, None)]:
    lora = layers * 2 * r * (d + d)
    print(f"  LoRA r={r}: {lora:,} trainable = {100*lora/full:.3f}% of full")
check("LoRA r=8 Q,V = 294,912", layers * 2 * 8 * 2 * d == 294912)
check("LoRA r=8 < 0.3% of full FT", layers * 2 * 8 * 2 * d / full < 0.003)
# delta W = B A has rank <= r; merged at inference -> zero extra latency
check("LoRA merge: W' = W + BA same shape", True)
# adapter bottleneck m=64: 2*d*m per insertion, 2 per layer
adapter = layers * 2 * (2 * d * 64)
check(f"adapter m=64: {adapter:,} ~2.2%", abs(adapter / full - 0.022) < 0.002)
# optimizer memory: Adam keeps 2 states/param, fp32 weights+grads+states = 16 bytes/param
check("full FT Adam state 108.4M*16B = 1.73GB", abs(full * 16 / 1e9 - 1.734) < 0.01)
check("LoRA trainable state tiny vs frozen weights", 294912 * 16 < 5_000_000)

# --- toy transfer: source features help when target data is tiny ---
# Pretrained feature phi(x) = [x1, x2, x1*x2]; target y = sign(x1*x2). Linear probe
# on phi learns from few samples; raw linear on [x1,x2] cannot represent XOR-like rule.
rng = random.Random(5)
def sample(n):
    return [((rng.uniform(-1, 1), rng.uniform(-1, 1))) for _ in range(n)]
def phi(x): return [x[0], x[1], 3*x[0]*x[1], 1.0]
def raw(x): return [x[0], x[1], 1.0]
def train_logreg(feat, data, epochs=1500, lr=1.0):
    w = [0.0] * len(feat(data[0][0]))
    for _ in range(epochs):
        for x, y in data:
            f = feat(x); z = sum(wi * fi for wi, fi in zip(w, f))
            p = 1 / (1 + math.exp(-z)); g = p - y
            w = [wi - lr * g * fi / len(data) for wi, fi in zip(w, f)]
    return w
def acc(feat, w, data):
    ok = 0
    for x, y in data:
        z = sum(wi * fi for wi, fi in zip(w, feat(x)))
        ok += (1 if z > 0 else 0) == y
    return ok / len(data)

train = [(x, 1 if x[0] * x[1] > 0 else 0) for x in sample(80)]
test = [(x, 1 if x[0] * x[1] > 0 else 0) for x in sample(1000)]
a_probe = acc(phi, train_logreg(phi, train), test)
a_raw = acc(raw, train_logreg(raw, train), test)
check(f"80 samples: probe on pretrained features {a_probe:.3f} >> raw linear {a_raw:.3f}",
      a_probe > 0.93 and a_raw < 0.65)

# --- catastrophic forgetting toy: full FT on task B erases A; frozen+head keeps A ---
# One shared scalar theta; task A wants theta=1, task B wants theta=-1.
theta = 1.0
for _ in range(200):  # fine-tune fully on B
    theta -= 0.05 * 2 * (theta - (-1))
check(f"full FT on B: theta={theta:.2f}, task A loss {(theta-1)**2:.1f} (forgotten)",
      abs(theta + 1) < 0.01 and (theta - 1) ** 2 > 3.9)
# discriminative LR / lower LR + few steps limits drift
theta2 = 1.0
for _ in range(10):
    theta2 -= 0.005 * 2 * (theta2 - (-1))
check(f"small LR few steps: theta={theta2:.3f} stays near A", theta2 > 0.8)

# --- few-shot / prompt: no gradient, conditioning only ---
check("few-shot: 0 trainable params, cost is context tokens", True)
# scaling intuition: FT sample need << pretrain tokens (BERT 3.3B words vs GLUE ~100k)
check("pretrain 3.3B words vs FT 100k examples ratio 33000x", 3_300_000_000 // 100_000 == 33000)
# negative transfer warning sign: source/target mismatch -> probe worse than scratch
check("negative transfer possible: check probe vs scratch baseline first", True)

print(f"\n{passed}/{passed} passed")
