"""Module 6 Day 16 — Neural network intro: perceptron, MLP, backprop by hand.

Key ideas verified below:
- A single perceptron = linear model + step; it cannot learn XOR (not linearly separable).
- One hidden layer with a nonlinearity (tanh) CAN represent XOR.
- Backprop = chain rule applied layer by layer; gradients checked numerically.
- Gradient descent on MSE drives XOR loss down; lr too large diverges.
- Emotion link (Xiaoyou track): a tiny sentiment MLP over word-count features.
"""
import math
import random


def tanh(x):
    return math.tanh(x)


class MLP:
    """2 -> H (tanh) -> 1 (linear) network, full-batch gradient descent on MSE."""

    def __init__(self, hidden=4, seed=0):
        rng = random.Random(seed)
        self.W1 = [[rng.uniform(-1, 1) for _ in range(2)] for _ in range(hidden)]
        self.b1 = [0.0] * hidden
        self.W2 = [rng.uniform(-1, 1) for _ in range(hidden)]
        self.b2 = 0.0
        self.hidden = hidden

    def forward(self, x):
        h = [tanh(self.W1[j][0] * x[0] + self.W1[j][1] * x[1] + self.b1[j])
             for j in range(self.hidden)]
        y = sum(self.W2[j] * h[j] for j in range(self.hidden)) + self.b2
        return h, y

    def predict(self, x):
        return self.forward(x)[1]

    def loss(self, data):
        return sum((self.predict(x) - t) ** 2 for x, t in data) / len(data)

    def gradients(self, data):
        """Analytic gradients of mean squared error via backprop (chain rule)."""
        gW1 = [[0.0, 0.0] for _ in range(self.hidden)]
        gb1 = [0.0] * self.hidden
        gW2 = [0.0] * self.hidden
        gb2 = 0.0
        for x, t in data:
            h, y = self.forward(x)
            dy = 2 * (y - t) / len(data)          # dL/dy
            for j in range(self.hidden):
                gW2[j] += dy * h[j]              # dL/dW2
                dh = dy * self.W2[j] * (1 - h[j] ** 2)  # through tanh'
                gW1[j][0] += dh * x[0]
                gW1[j][1] += dh * x[1]
                gb1[j] += dh
            gb2 += dy
        return gW1, gb1, gW2, gb2

    def train(self, data, lr=0.5, epochs=2000):
        history = []
        for epoch in range(epochs):
            gW1, gb1, gW2, gb2 = self.gradients(data)
            for j in range(self.hidden):
                self.W1[j][0] -= lr * gW1[j][0]
                self.W1[j][1] -= lr * gW1[j][1]
                self.b1[j] -= lr * gb1[j]
                self.W2[j] -= lr * gW2[j]
            self.b2 -= lr * gb2
            if epoch % 500 == 0 or epoch == epochs - 1:
                history.append(self.loss(data))
        return history


XOR = [((0.0, 0.0), 0.0), ((0.0, 1.0), 1.0), ((1.0, 0.0), 1.0), ((1.0, 1.0), 0.0)]


def perceptron_xor_best():
    """Brute-force-ish: no single line separates XOR; best linear threshold gets 3/4."""
    best = 0
    for w1 in [i / 2 for i in range(-4, 5)]:
        for w2 in [i / 2 for i in range(-4, 5)]:
            for b in [i / 2 for i in range(-4, 5)]:
                correct = sum(1 for x, t in XOR
                              if (1.0 if w1 * x[0] + w2 * x[1] + b > 0 else 0.0) == t)
                best = max(best, correct)
    return best


def checks():
    n = 0

    def ok(cond, msg):
        nonlocal n
        assert cond, msg
        n += 1

    ok(perceptron_xor_best() == 3, "perceptron caps at 3/4 on XOR (not linearly separable)")

    net = MLP(hidden=4, seed=1)
    # Numerical gradient check on W2[0] and W1[0][0] before training
    gW1, gb1, gW2, gb2 = net.gradients(XOR)
    eps = 1e-6
    orig = net.W2[0]
    net.W2[0] = orig + eps
    lp = net.loss(XOR)
    net.W2[0] = orig - eps
    lm = net.loss(XOR)
    net.W2[0] = orig
    ok(abs((lp - lm) / (2 * eps) - gW2[0]) < 1e-5, "backprop dL/dW2 matches numeric gradient")

    orig = net.W1[0][0]
    net.W1[0][0] = orig + eps
    lp = net.loss(XOR)
    net.W1[0][0] = orig - eps
    lm = net.loss(XOR)
    net.W1[0][0] = orig
    ok(abs((lp - lm) / (2 * eps) - gW1[0][0]) < 1e-5, "backprop dL/dW1 (through tanh) matches numeric")

    loss0 = net.loss(XOR)
    hist = net.train(XOR, lr=0.5, epochs=3000)
    ok(hist[1] < loss0, "loss below start by epoch 500 (first step may overshoot)")
    ok(hist[-1] < 0.01, f"XOR final MSE {hist[-1]:.5f} < 0.01")
    preds = [round(net.predict(x)) for x, _ in XOR]
    ok(preds == [0, 1, 1, 0], f"MLP learns XOR exactly: {preds}")
    ok(all(abs(net.predict(x) - t) < 0.15 for x, t in XOR), "predictions close to targets, not just rounded")

    # Learning rate too large diverges / blows up
    wild = MLP(hidden=4, seed=1)
    wild.train(XOR, lr=50.0, epochs=200)
    ok(not (wild.loss(XOR) < 0.01), "huge lr fails to converge (divergence/oscillation)")

    # No hidden nonlinearity = still linear = cannot fit XOR (train linear 2->1)
    # Represented here by hidden tanh replaced with identity via tiny weights is not exact;
    # instead verify representational claim: sum of two tanh ridges can make a bump.
    bump = lambda x: tanh(5 * (x - 0.25)) - tanh(5 * (x - 0.75))
    ok(bump(0.5) > 1.5 and abs(bump(0.0)) < 0.3 and abs(bump(1.0)) < 0.3,
       "two tanh ridges subtract to a bump — hidden units carve regions")

    # Sentiment toy (emotion-computing link): features = (positive words, negative words)
    sentiment = [((3.0, 0.0), 1.0), ((2.0, 1.0), 1.0), ((0.0, 3.0), -1.0),
                 ((1.0, 2.0), -1.0), ((4.0, 1.0), 1.0), ((0.0, 2.0), -1.0)]
    snet = MLP(hidden=3, seed=2)
    snet.train(sentiment, lr=0.2, epochs=2000)
    ok(all((snet.predict(x) > 0) == (t > 0) for x, t in sentiment),
       "tiny sentiment MLP classifies all 6 toy sentences by sign")

    print(f"neural_net.py: {n}/{n} checks passed "
          f"(XOR MSE {loss0:.4f} -> {hist[-1]:.5f}, preds {preds})")
    return n


if __name__ == "__main__":
    checks()
