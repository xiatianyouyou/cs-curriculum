"""Day02: randomized quicksort expectation, heapsort, linear-time sorts.
随机化快排期望、堆排序、线性排序。Deterministic seeds, exact checks."""
import math, random
from fractions import Fraction

passed = 0
def check(name, cond):
    global passed
    assert cond, name
    passed += 1
    print(f"ok {passed}: {name}")

# --- randomized quicksort: E[comparisons] = 2(n+1)H_n - 4n ---
def expected_comparisons(n):
    Hn = sum(Fraction(1, k) for k in range(1, n + 1))
    return 2 * (n + 1) * Hn - 4 * n

check("E[C] n=2 is exactly 1", expected_comparisons(2) == 1)
check("E[C] n=3 is exactly 8/3", expected_comparisons(3) == Fraction(8, 3))
# indicator proof: pair (i,j) compared w.p. 2/(j-i+1)
p = sum(Fraction(2, j - i + 1) for i in range(10) for j in range(i + 1, 10))
check("indicator sum = formula n=10", p == expected_comparisons(10))

def rqs_count(a, rng):
    a = list(a); comp = 0
    def qs(lo, hi):
        nonlocal comp
        if hi - lo < 2: return
        pi = rng.randrange(lo, hi)
        a[lo], a[pi] = a[pi], a[lo]
        pivot = a[lo]; i = lo + 1
        for j in range(lo + 1, hi):
            comp += 1
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]; i += 1
        a[lo], a[i - 1] = a[i - 1], a[lo]
        qs(lo, i - 1); qs(i, hi)
    qs(0, len(a))
    return a, comp

rng = random.Random(42)
n = 200
trials = [rqs_count(list(range(n)), rng)[1] for _ in range(300)]
mean = sum(trials) / len(trials); exp = float(expected_comparisons(n))
check(f"sorted input no longer worst: mean {mean:.0f} vs E {exp:.0f} (worst {n*(n-1)//2})",
      abs(mean - exp) / exp < 0.08 and max(trials) < n * (n - 1) // 4)
approx = 2 * (n + 1) * (math.log(n) + 0.5772156649) - 4 * n
check(f"E[C] ~ 2(n+1)(ln n+gamma)-4n = {approx:.0f}", abs(exp - approx) < 2)

# --- heapsort: build-heap is O(n), not O(n log n) ---
def sift_down(a, i, size, counter):
    while True:
        l, r, big = 2 * i + 1, 2 * i + 2, i
        if l < size:
            counter[0] += 1
            if a[l] > a[big]: big = l
        if r < size:
            counter[0] += 1
            if a[r] > a[big]: big = r
        if big == i: return
        a[i], a[big] = a[big], a[i]; i = big

def heapsort(a):
    a = list(a); c = [0]; n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(a, i, n, c)
    build = c[0]
    heap_ok = all(a[(i - 1) // 2] >= a[i] for i in range(1, n))
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end, c)
    return a, build, c[0], heap_ok

rng = random.Random(7)
data = [rng.randrange(10**6) for _ in range(1000)]
out, build, total, heap_ok = heapsort(data)
check("heapsort correct + heap property after build", out == sorted(data) and heap_ok)
check(f"build-heap comparisons {build} <= 2n", build <= 2 * 1000)
check(f"total comparisons {total} <= 2n log2 n ~ {int(2*1000*math.log2(1000))}",
      total <= 2 * 1000 * math.log2(1000))
# sum over heights: nodes at height h <= n/2^(h+1), cost O(h) -> O(n)
bound = sum(1000 / 2**(h + 1) * h for h in range(0, 11))
check(f"height-sum bound {bound:.0f} <= n", bound <= 1000)

# --- counting sort breaks comparison bound by using key structure ---
def counting_sort(a, k):
    cnt = [0] * (k + 1)
    for x in a: cnt[x] += 1
    for i in range(1, k + 1): cnt[i] += cnt[i - 1]
    out = [0] * len(a)
    for x in reversed(a):  # reversed traversal = stable
        cnt[x] -= 1; out[cnt[x]] = x
    return out

pairs = [(2, 'a'), (1, 'b'), (2, 'c'), (1, 'd')]
keys = [p[0] for p in pairs]
check("counting sort correct", counting_sort([3, 1, 2, 1, 3, 0], 3) == [0, 1, 1, 2, 3, 3])
# stability via same reversed-placement on pairs
cnt = [0] * 3
for x in keys: cnt[x] += 1
for i in range(1, 3): cnt[i] += cnt[i - 1]
stable_out = [None] * 4
for p in reversed(pairs):
    cnt[p[0]] -= 1; stable_out[cnt[p[0]]] = p
check("counting sort stable", stable_out == [(1, 'b'), (1, 'd'), (2, 'a'), (2, 'c')])

# radix sort LSD: d passes of stable counting sort, O(d(n+k))
def radix_sort(a, base=10):
    a = list(a); exp = 1
    while max(a) // exp > 0:
        cnt = [0] * base
        for x in a: cnt[(x // exp) % base] += 1
        for i in range(1, base): cnt[i] += cnt[i - 1]
        out = [0] * len(a)
        for x in reversed(a):
            d = (x // exp) % base; cnt[d] -= 1; out[cnt[d]] = x
        a = out; exp *= base
    return a

rng = random.Random(3)
data = [rng.randrange(10**6) for _ in range(500)]
check("radix LSD 6 passes correct", radix_sort(data) == sorted(data))
check("32-bit keys base 2^8: 4 passes of n+256", 32 // 8 == 4)
# bucket sort expectation intuition: uniform keys -> bucket size ~ Poisson(1)
rng = random.Random(11)
buckets = [0] * 1000
for _ in range(1000): buckets[min(999, int(rng.random() * 1000))] += 1
check(f"max bucket {max(buckets)} small under uniform", max(buckets) <= 8)

print(f"\n{passed}/{passed} passed")
