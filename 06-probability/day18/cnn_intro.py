"""Module 6 Day 18 - CNN intro: convolution, pooling, parameter sharing.
卷积=小滤波器滑过全图共享权重；池化降采样；平移等变。"""
import math, random

def conv2d(x, k, stride=1, pad=0):
    """Cross-correlation (what CNNs call convolution). x,k: list of rows."""
    H, W, kh, kw = len(x), len(x[0]), len(k), len(k[0])
    xp = [[0.0]*(W+2*pad) for _ in range(H+2*pad)]
    for i in range(H):
        for j in range(W): xp[i+pad][j+pad] = x[i][j]
    oh, ow = (H+2*pad-kh)//stride + 1, (W+2*pad-kw)//stride + 1
    return [[sum(xp[i*stride+u][j*stride+v]*k[u][v]
                 for u in range(kh) for v in range(kw))
             for j in range(ow)] for i in range(oh)]

def pool(x, size=2, stride=2, mode="max"):
    H, W = len(x), len(x[0])
    f = max if mode == "max" else lambda v: sum(v)/len(v)
    return [[f([x[i*stride+u][j*stride+v] for u in range(size) for v in range(size)])
             for j in range((W-size)//stride+1)]
            for i in range((H-size)//stride+1)]

def relu(x): return [[max(0.0, v) for v in row] for row in x]

if __name__ == "__main__":
    n = 0
    def ok(cond, msg):
        global n; assert cond, msg; n += 1; print(f"ok {n}: {msg}")
    img = [[1,2,3],[4,5,6],[7,8,9]]
    out = conv2d(img, [[1,0],[0,-1]])
    ok(out == [[-4,-4],[-4,-4]], f"2x2 conv manual check {out}")
    ok(len(conv2d(img, [[1,0,1]]*3, pad=1)) == 3, "pad=1 keeps 3x3 size (same conv)")
    ok(len(conv2d([[0]*8 for _ in range(8)], [[1]*3]*3, stride=2)) == 3,
       "8x8, k=3, stride=2 -> floor((8-3)/2)+1=3")
    ok(pool([[1,3,2,4],[5,6,1,2],[0,1,9,3],[2,2,4,8]]) == [[6,4],[2,9]],
       "2x2 max pool manual check")
    ok(pool([[1,3],[5,7]], mode="avg") == [[4.0]], "avg pool")
    # parameter sharing: 32x32x3 -> 64 filters 3x3 vs fully connected to 64
    conv_params = 64*(3*3*3 + 1)
    fc_params = (32*32*3)*64 + 64
    ok(conv_params == 1792 and fc_params == 196672 and fc_params/conv_params > 100,
       f"conv {conv_params} params vs FC {fc_params} (>100x fewer)")
    # translation equivariance: shift input right by 1 -> feature map shifts right by 1
    base = [[0]*6 for _ in range(6)]; base[2][2] = 1.0
    shifted = [[0]*6 for _ in range(6)]; shifted[2][3] = 1.0
    k = [[1,0,-1],[2,0,-2],[1,0,-1]]  # Sobel vertical-edge
    a, b = conv2d(base, k), conv2d(shifted, k)
    ok(all(abs(b[i][j+1]-a[i][j]) < 1e-9 for i in range(4) for j in range(3)),
       "shift input -> feature map shifts equally (equivariance)")
    # Sobel on a vertical edge: strong response at edge, ~0 in flat regions
    edge = [[0,0,1,1]]*4
    resp = conv2d(edge, k)
    # cross-correlation does not flip the kernel, so 0->1 edge gives -4 (magnitude 4)
    ok(resp[0] == [-4, -4], f"Sobel edge response {resp[0]} (flat interior would be 0)")
    ok(relu([[-1,2],[3,-4]]) == [[0.0,2],[3,0.0]], "ReLU clips negatives")
    # output-size formula across configs
    ok(all(len(conv2d([[0]*W for _ in range(W)], [[1]*K]*K, stride=S, pad=P))
           == (W+2*P-K)//S+1
           for W,K,S,P in [(32,3,1,1),(32,5,2,0),(28,3,1,0),(224,7,2,3)]),
       "output size formula (W+2P-K)/S+1 on 4 configs")
    # train ONE 2x2 filter by gradient descent to detect pattern [[1,0],[0,1]]
    # vs its opposite; gradient checked numerically first
    random.seed(3)
    data = [([[1,0],[0,1]], 1), ([[0,1],[1,0]], 0),
            ([[1,0],[0,1]], 1), ([[0,1],[1,0]], 0)]
    w = [[random.uniform(-.5,.5) for _ in range(2)] for _ in range(2)]; bias = 0.0
    def loss(w, bias):
        tot = 0.0
        for x, y in data:
            z = conv2d(x, w)[0][0] + bias
            p = 1/(1+math.exp(-z)); tot += -(y*math.log(p)+(1-y)*math.log(1-p))
        return tot/len(data)
    eps = 1e-6; w2 = [row[:] for row in w]; w2[0][0] += eps
    num_grad = (loss(w2, bias)-loss(w, bias))/eps
    # analytic: dL/dw00 = mean((p-y)*x00)
    ana = sum(((1/(1+math.exp(-(conv2d(x,w)[0][0]+bias))))-y)*x[0][0]
              for x, y in data)/len(data)
    ok(abs(num_grad-ana) < 1e-5, f"filter gradient numeric {num_grad:.4f} vs analytic {ana:.4f}")
    l0 = loss(w, bias)
    for _ in range(300):
        gw = [[0.0]*2 for _ in range(2)]; gb = 0.0
        for x, y in data:
            p = 1/(1+math.exp(-(conv2d(x,w)[0][0]+bias))); d = (p-y)/len(data)
            for u in range(2):
                for v in range(2): gw[u][v] += d*x[u][v]
            gb += d
        for u in range(2):
            for v in range(2): w[u][v] -= 0.5*gw[u][v]
        bias -= 0.5*gb
    preds = [1 if conv2d(x, w)[0][0]+bias > 0 else 0 for x, _ in data]
    ok(loss(w, bias) < l0/5 and preds == [y for _, y in data],
       f"learned filter loss {l0:.3f}->{loss(w,bias):.3f}, preds {preds}, w00={w[0][0]:.2f} w01={w[0][1]:.2f}")
    print(f"{n}/{n} passed")
