"""Day49 Module8 Day01: sorting + divide & conquer.
Merge sort (stable, Theta(n log n) always, Theta(n) extra),
quicksort (in-place, avg n log n, worst n^2 on sorted+first-pivot),
insertion sort (adaptive: O(n) on sorted), inversion counting via merge,
master theorem cases, comparison lower bound log2(n!).
"""
import math, random

def merge_sort(a):
    if len(a) <= 1: return list(a)
    m = len(a)//2
    L, R = merge_sort(a[:m]), merge_sort(a[m:])
    out, i, j = [], 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]: out.append(L[i]); i += 1   # <= keeps stability
        else: out.append(R[j]); j += 1
    return out + L[i:] + R[j:]

def quicksort(a, pivot='first'):
    a = list(a); comps = [0]
    def qs(lo, hi):
        if hi - lo <= 1: return
        p = lo if pivot == 'first' else (lo+hi-1)//2
        a[p], a[hi-1] = a[hi-1], a[p]
        store = lo
        for i in range(lo, hi-1):
            comps[0] += 1
            if a[i] < a[hi-1]:
                a[store], a[i] = a[i], a[store]; store += 1
        a[store], a[hi-1] = a[hi-1], a[store]
        qs(lo, store); qs(store+1, hi)
    qs(0, len(a))
    return a, comps[0]

def insertion_sort(a):
    a = list(a); comps = 0
    for i in range(1, len(a)):
        x, j = a[i], i-1
        while j >= 0:
            comps += 1
            if a[j] <= x: break
            a[j+1] = a[j]; j -= 1
        a[j+1] = x
    return a, comps

def count_inversions(a):
    if len(a) <= 1: return list(a), 0
    m = len(a)//2
    L, cl = count_inversions(a[:m]); R, cr = count_inversions(a[m:])
    out, i, j, cross = [], 0, 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]: out.append(L[i]); i += 1
        else:
            out.append(R[j]); j += 1; cross += len(L) - i  # all remaining L > R[j]
    return out + L[i:] + R[j:], cl + cr + cross

def master(a, b, d):
    """T(n)=aT(n/b)+Theta(n^d). Return case description exponent."""
    crit = math.log(a, b)
    if d < crit: return ('case1', crit)
    if abs(d-crit) < 1e-9: return ('case2', crit)  # Theta(n^crit log n)
    return ('case3', d)

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

rng = random.Random(49)
data = [rng.randint(0, 999) for _ in range(500)]
chk("merge_sort correct", merge_sort(data) == sorted(data))
chk("merge_sort stable", merge_sort([(1,'a'),(0,'b'),(1,'c')]) == [(0,'b'),(1,'a'),(1,'c')])
q, qc = quicksort(data, 'mid')
chk("quicksort correct", q == sorted(data))
sorted100 = list(range(100))
_, worst = quicksort(sorted100, 'first')
chk("quicksort worst = n(n-1)/2 = 4950", worst == 4950)
_, midc = quicksort(sorted100, 'mid')
chk("quicksort mid-pivot on sorted << worst", midc < 1000)
_, ins_sorted = insertion_sort(sorted100)
chk("insertion on sorted = n-1 = 99 comps", ins_sorted == 99)
_, ins_rev = insertion_sort(sorted100[::-1])
chk("insertion on reversed = n(n-1)/2 = 4950", ins_rev == 4950)
_, inv = count_inversions([2,4,1,3,5])
chk("inversions [2,4,1,3,5] = 3", inv == 3)
_, inv_rev = count_inversions(sorted100[::-1])
chk("inversions reversed100 = 4950", inv_rev == 4950)
_, inv_sorted = count_inversions(sorted100)
chk("inversions sorted = 0", inv_sorted == 0)
chk("master merge sort 2,2,1 case2", master(2,2,1)[0] == 'case2')
chk("master binary search 1,2,0 case2", master(1,2,0)[0] == 'case2')
chk("master karatsuba-ish 3,2,1 case1 exp~1.585", master(3,2,1)[0]=='case1' and abs(master(3,2,1)[1]-1.585)<0.001)
chk("master 2,2,2 case3", master(2,2,2) == ('case3', 2))
# comparison lower bound: any comparison sort needs >= ceil(log2(n!)) comps worst-case
lb10 = math.ceil(math.log2(math.factorial(10)))
chk("lower bound n=10 ceil(log2 10!) = 22", lb10 == 22)
# merge sort comparisons <= n*ceil(log2 n) - 2^ceil + 1 (known bound), n=8 -> 17
def merge_comps(a):
    if len(a) <= 1: return list(a), 0
    m = len(a)//2
    L, cl = merge_sort_c(a[:m]); R, cr = merge_sort_c(a[m:])
    out, i, j, c = [], 0, 0, 0
    while i < len(L) and j < len(R):
        c += 1
        if L[i] <= R[j]: out.append(L[i]); i += 1
        else: out.append(R[j]); j += 1
    return out + L[i:] + R[j:], cl+cr+c
def merge_sort_c(a): return merge_comps(a)
worst8 = max(merge_comps(list(p))[1] for p in __import__('itertools').permutations(range(8)))
chk("merge worst comps n=8 = 17", worst8 == 17)
chk("empty/singleton", merge_sort([])==[] and merge_sort([7])==[7] and quicksort([])[0]==[])
chk("duplicates kept", merge_sort([3,1,3,1]) == [1,1,3,3])

for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}")
assert all(ok for _, ok in checks)
