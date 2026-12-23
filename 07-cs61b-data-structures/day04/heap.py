"""Module 7 Day 4 - binary heap / priority queue. / 二叉堆与优先队列"""
import heapq, random

class MinHeap:
    """Array-backed complete binary tree; parent=(i-1)//2, children=2i+1,2i+2.
    Invariant: every parent <= its children (heap order), NOT fully sorted."""
    def __init__(self, items=None):
        self.a = list(items) if items else []
        for i in range(len(self.a)//2 - 1, -1, -1):  # heapify: sift down, O(n)
            self._sift_down(i)
    def __len__(self): return len(self.a)
    def peek(self):
        if not self.a: raise IndexError("peek from empty heap")
        return self.a[0]
    def push(self, x):
        self.a.append(x); self._sift_up(len(self.a)-1)
    def pop(self):
        if not self.a: raise IndexError("pop from empty heap")
        top, last = self.a[0], self.a.pop()
        if self.a:
            self.a[0] = last; self._sift_down(0)
        return top
    def _sift_up(self, i):
        while i > 0:
            p = (i-1)//2
            if self.a[p] <= self.a[i]: break
            self.a[p], self.a[i] = self.a[i], self.a[p]; i = p
    def _sift_down(self, i):
        n = len(self.a)
        while True:
            l, r, m = 2*i+1, 2*i+2, i
            if l < n and self.a[l] < self.a[m]: m = l
            if r < n and self.a[r] < self.a[m]: m = r
            if m == i: break
            self.a[i], self.a[m] = self.a[m], self.a[i]; i = m
    def check_invariant(self):
        return all(self.a[(i-1)//2] <= self.a[i] for i in range(1, len(self.a)))

def heapsort(xs):
    h = MinHeap(xs); return [h.pop() for _ in range(len(h))]

def top_k(xs, k):
    """k largest with a size-k min-heap: O(n log k), O(k) memory."""
    h = MinHeap()
    for x in xs:
        if len(h) < k: h.push(x)
        elif k and x > h.peek(): h.pop(); h.push(x)
    return sorted(h.a, reverse=True)

class PriorityQueue:
    """(priority, counter, item): counter breaks ties FIFO, item never compared."""
    def __init__(self): self.h = MinHeap(); self.c = 0
    def push(self, priority, item):
        self.h.push((priority, self.c, item)); self.c += 1
    def pop(self): return self.h.pop()[2]
    def __len__(self): return len(self.h)

if __name__ == "__main__":
    n = 0
    def ok(cond, msg):
        global n; assert cond, msg; n += 1; print(f"ok {n}: {msg}")
    random.seed(7)
    data = [random.randint(0, 999) for _ in range(500)]
    h = MinHeap(data)
    ok(h.check_invariant() and h.peek() == min(data), "heapify invariant + peek=min")
    ok([h.pop() for _ in range(len(data))] == sorted(data), "500 pops = sorted order")
    h = MinHeap()
    for x in [5, 1, 4, 1, 3]: h.push(x)
    ok(h.check_invariant() and [h.pop() for _ in range(5)] == [1, 1, 3, 4, 5],
       "push/pop with duplicates")
    try:
        MinHeap().pop(); ok(False, "empty pop raises")
    except IndexError: ok(True, "empty pop raises IndexError")
    ok(heapsort(data) == sorted(data), "heapsort 500 random")
    ok(top_k(data, 10) == sorted(data, reverse=True)[:10], "top-10 of 500")
    ok(top_k([3, 1, 2], 5) == [3, 2, 1] and top_k([3, 1], 0) == [], "top_k k>n and k=0")
    pq = PriorityQueue()
    pq.push(2, "b1"); pq.push(1, "a"); pq.push(2, "b2"); pq.push(3, "c")
    ok([pq.pop() for _ in range(4)] == ["a", "b1", "b2", "c"],
       "priority queue: priority order, FIFO tie-break")
    pq.push(1, {"uncomparable": True}); pq.push(1, {"x": 1})
    ok(len(pq) == 2 and pq.pop() == {"uncomparable": True},
       "counter tie-break: dict items never compared")
    # heapify is O(n): sift-down swaps bounded by ~n, vs n pushes O(n log n) comparisons
    h = MinHeap(list(range(1023, -1, -1)))  # worst case descending
    ok(h.check_invariant() and h.peek() == 0, "heapify descending 1024")
    # cross-check against stdlib heapq on same stream
    ref, mine = [], MinHeap()
    for x in data[:200]:
        heapq.heappush(ref, x); mine.push(x)
    ok([mine.pop() for _ in range(200)] == [heapq.heappop(ref) for _ in range(200)],
       "matches heapq pop sequence")
    # merge k sorted lists with heap: O(N log k)
    lists = [sorted(random.sample(range(1000), 50)) for _ in range(8)]
    pq = PriorityQueue()
    for li, lst in enumerate(lists): pq.push(lst[0], (li, 0))
    merged = []
    while len(pq):
        li, idx = pq.pop(); merged.append(lists[li][idx])
        if idx + 1 < len(lists[li]): pq.push(lists[li][idx+1], (li, idx+1))
    ok(merged == sorted(sum(lists, [])), "merge 8 sorted lists via heap")
    # streaming median idea: max-heap low half (negated) + min-heap high half
    lo, hi, meds, stream = MinHeap(), MinHeap(), [], [5, 1, 9, 3, 7, 2]
    for x in stream:
        lo.push(-x)
        if len(lo) > len(hi) + 1: hi.push(-lo.pop())
        elif hi and -lo.peek() > hi.peek():
            a, b = -lo.pop(), hi.pop(); lo.push(-b); hi.push(a)
        meds.append(-lo.peek())
    ok(meds == [5, 1, 5, 3, 5, 3], f"two-heap lower-median stream {meds}")
    # sift-up path length = tree height ~ log2(n): push into 1023-heap moves <=10
    h = MinHeap(list(range(1023))); before = list(h.a); h.push(-1)
    ok(h.peek() == -1 and h.check_invariant(), "push new min sifts to root")
    print(f"{n}/{n} passed")
