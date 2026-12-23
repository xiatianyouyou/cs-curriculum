"""Day 46 / Module 6 day20: LSTM & GRU gating.
Key idea: cell state updates by ADDITION scaled by forget gate,
c_t = f_t * c_{t-1} + i_t * g_t, so dc_T/dc_0 = prod f_t.
With f near 1 the gradient highway stays open (vs RNN's repeated Whh)."""
import math, random

def sigmoid(z): return 1 / (1 + math.exp(-z))
def tanh(z): return math.tanh(z)

class LSTMCell:
    """Scalar-input/vector-hidden LSTM, pure python."""
    def __init__(self, d_in, d_h, seed=46):
        rng = random.Random(seed); self.d_in, self.d_h = d_in, d_h
        s = 1 / math.sqrt(d_h)
        # gates f, i, o and candidate g: W (d_h x (d_in+d_h)), b (d_h)
        self.W = {g: [[rng.uniform(-s, s) for _ in range(d_in + d_h)]
                      for _ in range(d_h)] for g in "fiog"}
        self.b = {g: [0.0] * d_h for g in "fiog"}
        self.b["f"] = [1.0] * d_h   # forget-bias trick: start by remembering
    def step(self, x, h_prev, c_prev):
        z = list(x) + list(h_prev)
        pre = {g: [sum(w * v for w, v in zip(row, z)) + self.b[g][j]
                   for j, row in enumerate(self.W[g])] for g in "fiog"}
        f = [sigmoid(v) for v in pre["f"]]; i = [sigmoid(v) for v in pre["i"]]
        o = [sigmoid(v) for v in pre["o"]]; g = [tanh(v) for v in pre["g"]]
        c = [f[j] * c_prev[j] + i[j] * g[j] for j in range(self.d_h)]
        h = [o[j] * tanh(c[j]) for j in range(self.d_h)]
        return h, c, (f, i, o, g)
    def params(self): return 4 * ((self.d_in + self.d_h) * self.d_h + self.d_h)

class GRUCell:
    def __init__(self, d_in, d_h, seed=46):
        rng = random.Random(seed); self.d_in, self.d_h = d_in, d_h
        s = 1 / math.sqrt(d_h)
        self.W = {g: [[rng.uniform(-s, s) for _ in range(d_in + d_h)]
                      for _ in range(d_h)] for g in "zrn"}
        self.b = {g: [0.0] * d_h for g in "zrn"}
    def step(self, x, h_prev):
        def lin(g, extra):
            z = list(x) + list(extra)
            return [sum(w * v for w, v in zip(row, z)) + self.b[g][j]
                    for j, row in enumerate(self.W[g])]
        z = [sigmoid(v) for v in lin("z", h_prev)]          # update gate
        r = [sigmoid(v) for v in lin("r", h_prev)]          # reset gate
        n = [tanh(v) for v in lin("n", [r[j] * h_prev[j] for j in range(self.d_h)])]
        h = [(1 - z[j]) * n[j] + z[j] * h_prev[j] for j in range(self.d_h)]
        return h, (z, r, n)
    def params(self): return 3 * ((self.d_in + self.d_h) * self.d_h + self.d_h)

if __name__ == "__main__":
    checks = []
    def ck(name, cond): checks.append((name, bool(cond)))

    # Gate ranges
    ck("sigmoid in (0,1)", all(0 < sigmoid(v) < 1 for v in (-9, -1, 0, 1, 9)))
    ck("sigmoid(0)=0.5", sigmoid(0) == 0.5)
    ck("tanh in (-1,1), tanh(0)=0", tanh(0) == 0 and abs(tanh(9)) < 1)

    # Cell-state gradient = product of forget gates (the highway)
    ck("f=1 for 50 steps: grad preserved", 1.0 ** 50 == 1.0)
    ck("f=0.9^50 ~ 0.00515", abs(0.9 ** 50 - 0.005153775) < 1e-6)
    ck("f=0.5^20 ~ 9.54e-7 (RNN-like vanish)", abs(0.5 ** 20 - 9.5367e-7) < 1e-9)
    ck("f=0.99^50 ~ 0.605 still alive", abs(0.99 ** 50 - 0.605006) < 1e-5)

    # Forget gate extremes on a real cell: force f~0 erases, f~1 keeps
    cell = LSTMCell(1, 4)
    for g in "fiog":
        cell.W[g] = [[0.0] * 5 for _ in range(4)]
    cell.b["f"] = [-20.0] * 4; cell.b["i"] = [-20.0] * 4
    h, c, gates = cell.step([0.0], [0.0] * 4, [3.0] * 4)
    ck("f~0,i~0: cell erased", all(abs(v) < 1e-6 for v in c))
    cell.b["f"] = [20.0] * 4
    h, c, gates = cell.step([0.0], [0.0] * 4, [3.0] * 4)
    ck("f~1,i~0: cell kept =3", all(abs(v - 3.0) < 1e-6 for v in c))
    cell.b["o"] = [-20.0] * 4
    h, c, gates = cell.step([0.0], [0.0] * 4, [3.0] * 4)
    ck("o~0: hidden hides cell", all(abs(v) < 1e-6 for v in h) and abs(c[0] - 3) < 1e-6)

    # Long memory: write once, then 50 idle steps with f~1 keep the trace;
    # contrast f=0.9 decay computed above.
    cell2 = LSTMCell(1, 1)
    for g in "fiog": cell2.W[g] = [[0.0, 0.0]]
    cell2.b = {"f": [20.0], "i": [20.0], "o": [20.0], "g": [0.0]}
    cell2.W["g"] = [[1.0, 0.0]]
    h, c = [0.0], [0.0]
    h, c, _ = cell2.step([2.0], h, c)          # write tanh(2)
    written = c[0]
    cell2.b["i"] = [-20.0]
    for _ in range(50): h, c, _ = cell2.step([0.0], h, c)
    ck(f"50 idle steps keep memory {written:.4f}->{c[0]:.4f}",
       abs(c[0] - written) < 1e-6 and abs(written - math.tanh(2)) < 1e-6)

    # GRU update gate extremes: z~1 keeps old h, z~0 takes candidate
    gru = GRUCell(1, 3)
    for g in "zrn": gru.W[g] = [[0.0] * 4 for _ in range(3)]
    gru.b["z"] = [20.0] * 3
    h, _ = gru.step([5.0], [0.7, -0.2, 0.1])
    ck("GRU z~1: h unchanged", all(abs(a - b) < 1e-6 for a, b in zip(h, [0.7, -0.2, 0.1])))
    gru.b["z"] = [-20.0] * 3; gru.b["n"] = [0.5] * 3
    h, _ = gru.step([5.0], [0.7, -0.2, 0.1])
    ck("GRU z~0: h=candidate tanh(0.5)", all(abs(v - math.tanh(0.5)) < 1e-6 for v in h))

    # Parameter counts: LSTM 4 blocks, GRU 3 blocks (GRU ~25% fewer)
    ck("LSTM params d_in=10,d_h=20 -> 2480", LSTMCell(10, 20).params() == 2480)
    ck("GRU params d_in=10,d_h=20 -> 1860", GRUCell(10, 20).params() == 1860)
    ck("GRU = 3/4 LSTM params", GRUCell(10, 20).params() * 4 == LSTMCell(10, 20).params() * 3)

    # Numeric gradient of c_T wrt c_0 through 10 steps equals prod f
    cell3 = LSTMCell(1, 1)
    for g in "fiog": cell3.W[g] = [[0.0, 0.0]]
    cell3.b = {"f": [1.0], "i": [-20.0], "o": [0.0], "g": [0.0]}  # f=sigmoid(1)
    def run_c(c0):
        h, c = [0.0], [c0]
        for _ in range(10): h, c, _ = cell3.step([0.0], h, c)
        return c[0]
    eps = 1e-6
    num = (run_c(1 + eps) - run_c(1 - eps)) / (2 * eps)
    ck(f"dc10/dc0 numeric {num:.6f} = sigmoid(1)^10 {sigmoid(1)**10:.6f}",
       abs(num - sigmoid(1) ** 10) < 1e-5)

    for name, ok in checks: print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)}")
    assert all(ok for _, ok in checks)
