"""Module 6 closing checkpoint: Bayes/CLT/MLE/CI/regression/Markov-Chebyshev.
Integrates day01-25: conditional prob, expectation, limit theorems,
estimation, inference, ML foundations. Seeded, self-checking."""
import math, random, statistics

def main():
    passed = 0
    def check(name, cond, detail=""):
        nonlocal passed
        assert cond, f"FAIL {name} {detail}"
        passed += 1; print(f"ok {name} {detail}")
    rng = random.Random(42)

    # 1 Bayes: disease test, base rate dominates
    prior, sens, fpr = 0.001, 0.99, 0.05
    post = sens*prior / (sens*prior + fpr*(1-prior))
    check("bayes_base_rate", abs(post - 0.0194) < 0.001, f"P(D|+)={post:.4f}")
    # 2 linearity of expectation without independence: coupon-ish indicator sum
    # E[#fixed points in random perm of 50] = 1 exactly; simulate
    trials = 4000; tot = 0
    for _ in range(trials):
        p = list(range(50)); rng.shuffle(p)
        tot += sum(1 for i, x in enumerate(p) if i == x)
    check("linearity_fixed_points", abs(tot/trials - 1) < 0.08, f"mean={tot/trials:.3f}")
    # 3 Var of sum needs covariance: correlated pair
    xs, ys = [], []
    for _ in range(20000):
        z = rng.gauss(0, 1); xs.append(z); ys.append(0.8*z + 0.6*rng.gauss(0, 1))
    cov = statistics.covariance(xs, ys)
    var_sum = statistics.variance([x+y for x, y in zip(xs, ys)])
    pred = statistics.variance(xs) + statistics.variance(ys) + 2*cov
    check("var_sum_cov", abs(var_sum - pred) < 0.05 and abs(cov - 0.8) < 0.05,
          f"cov={cov:.3f} var_sum={var_sum:.3f} pred={pred:.3f}")
    # 4 CLT: mean of 100 exponentials ~ Normal(1, 0.1); coverage of +-1.96sd
    means = [statistics.mean(rng.expovariate(1) for _ in range(100)) for _ in range(3000)]
    cov95 = sum(1 for m in means if abs(m-1) < 1.96*0.1)/len(means)
    check("clt_coverage", 0.92 < cov95 < 0.98, f"coverage={cov95:.3f} sd={statistics.pstdev(means):.3f}")
    # 5 LLN rate: sd of mean shrinks as 1/sqrt(n)
    s10 = statistics.pstdev([statistics.mean(rng.random() for _ in range(10)) for _ in range(2000)])
    s1000 = statistics.pstdev([statistics.mean(rng.random() for _ in range(1000)) for _ in range(2000)])
    check("lln_sqrt_rate", 7 < s10/s1000 < 13, f"ratio={s10/s1000:.2f} (theory 10)")
    # 6 MLE Bernoulli = sample mean; MLE normal sigma uses /n (biased) vs /(n-1)
    data = [rng.gauss(5, 2) for _ in range(500)]
    mu = statistics.mean(data)
    sig_mle = math.sqrt(sum((x-mu)**2 for x in data)/len(data))
    sig_unb = statistics.stdev(data)
    check("mle_normal", abs(mu-5) < 0.3 and sig_mle < sig_unb and abs(sig_mle-2) < 0.2,
          f"mu={mu:.3f} sig_mle={sig_mle:.3f} sig_unb={sig_unb:.3f}")
    # 7 Beta-Binomial conjugacy: prior Beta(2,2), 7H3T -> posterior mean 9/14
    check("beta_conjugate", abs((2+7)/(2+2+10) - 9/14) < 1e-12, "post mean=0.643")
    # 8 CI width shrinks 1/sqrt(n): quadrupling n halves width
    def ci_width(n):
        d = [rng.gauss(0, 1) for _ in range(n)]
        return 2*1.96*statistics.stdev(d)/math.sqrt(n)
    w1, w4 = statistics.mean(ci_width(100) for _ in range(50)), statistics.mean(ci_width(400) for _ in range(50))
    check("ci_width_sqrt", 1.7 < w1/w4 < 2.3, f"ratio={w1/w4:.2f}")
    # 9 Chebyshev is loose vs actual normal tail
    tail = sum(1 for _ in range(50000) if abs(rng.gauss(0,1)) >= 3)/50000
    check("chebyshev_loose", tail < 0.01 < 1/9, f"actual={tail:.4f} bound={1/9:.4f}")
    # 10 Markov: P(X>=a) <= E[X]/a for nonnegative
    exps = [rng.expovariate(1) for _ in range(50000)]
    p_ge5 = sum(1 for x in exps if x >= 5)/len(exps)
    check("markov_bound", p_ge5 <= 0.2 and abs(p_ge5 - math.exp(-5)) < 0.003,
          f"P={p_ge5:.4f} bound=0.2 exact={math.exp(-5):.4f}")
    # 11 OLS recovers slope; R^2 high when noise small
    xs = [rng.uniform(0, 10) for _ in range(300)]
    ys = [2 + 3*x + rng.gauss(0, 0.5) for x in xs]
    mx, my = statistics.mean(xs), statistics.mean(ys)
    slope = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
    inter = my - slope*mx
    ss_res = sum((y-(inter+slope*x))**2 for x, y in zip(xs, ys))
    ss_tot = sum((y-my)**2 for y in ys)
    check("ols_recover", abs(slope-3) < 0.1 and abs(inter-2) < 0.3 and 1-ss_res/ss_tot > 0.99,
          f"slope={slope:.3f} inter={inter:.3f} R2={1-ss_res/ss_tot:.4f}")
    # 12 Bias-variance: degree-9 poly overfits vs degree-1 on linear truth
    def polyfit_err(deg, ntr=15):
        xtr = [i/(ntr-1) for i in range(ntr)]
        ytr = [1 + 2*x + rng.gauss(0, 0.1) for x in xtr]
        # Vandermonde normal equations via simple Gaussian elimination
        A = [[sum(x**(i+j) for x in xtr) for j in range(deg+1)] for i in range(deg+1)]
        b = [sum(y*x**i for x, y in zip(xtr, ytr)) for i in range(deg+1)]
        for c in range(deg+1):
            piv = max(range(c, deg+1), key=lambda r: abs(A[r][c])); A[c], A[piv] = A[piv], A[c]; b[c], b[piv] = b[piv], b[c]
            for r in range(deg+1):
                if r != c:
                    f = A[r][c]/A[c][c]
                    for k in range(c, deg+1): A[r][k] -= f*A[c][k]
                    b[r] -= f*b[c]
        coef = [b[i]/A[i][i] for i in range(deg+1)]
        xte = [rng.random() for _ in range(500)]
        return statistics.mean((sum(coef[i]*x**i for i in range(deg+1)) - (1+2*x))**2 for x in xte)
    e1 = statistics.mean(polyfit_err(1) for _ in range(30))
    e9 = statistics.mean(polyfit_err(9) for _ in range(30))
    check("bias_variance_overfit", e9 > 3*e1, f"deg1={e1:.4f} deg9={e9:.4f}")
    print(f"{passed}/12 passed — module 6 checkpoint")

if __name__ == "__main__":
    main()
