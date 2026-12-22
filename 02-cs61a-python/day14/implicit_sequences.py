"""Day 14: CP 4.1/4.2 implicit sequences — iterators, iterables, generators, lazy."""
from itertools import islice

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))

# range is implicit: huge range, O(1) storage, computed on demand
r = range(10000, 1000000000)
check("range on demand", r[45006230] == 45016230 and len(r) == 999990000)

# iterator: sequential access + StopIteration; iter(iterator) is itself
it = iter([2, 3, 5, 7])
check("next sequence", [next(it), next(it)] == [2, 3])
check("iter(it) is it", iter(it) is it)
check("rest then exhausted", list(it) == [5, 7] and list(it) == [])
try:
    next(it); raised = False
except StopIteration:
    raised = True
check("StopIteration raised", raised)

# iterable vs iterator: list can be re-iterated, iterator cannot
lst = [1, 2, 3]
check("iterable reusable", list(iter(lst)) == list(iter(lst)) == lst)

# lazy built-ins: map/filter/zip compute on demand
calls = []
def track(x):
    calls.append(x); return x * x
m = map(track, range(100))
check("map lazy before next", calls == [])
check("map computes one", next(m) == 0 and calls == [0])
check("filter+zip", list(zip(filter(lambda x: x % 2, range(6)), "abc")) == [(1, 'a'), (3, 'b'), (5, 'c')])

# generator: infinite sequence, take finite prefix
def naturals():
    n = 0
    while True:
        yield n
        n += 1
check("infinite naturals prefix", list(islice(naturals(), 5)) == [0, 1, 2, 3, 4])

def fibs():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
check("fib generator", list(islice(fibs(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13])

# custom iterable class via __iter__ generator (iterable interface)
class Countdown:
    def __init__(self, n): self.n = n
    def __iter__(self):
        n = self.n
        while n > 0:
            yield n
            n -= 1
cd = Countdown(3)
check("custom iterable reusable", list(cd) == [3, 2, 1] and list(cd) == [3, 2, 1])

# HCI/affective sync: lexicon sentiment baseline (lazy pipeline over tokens)
lexicon = {"happy": 1, "great": 1, "sad": -1, "awful": -1}
score = sum(lexicon.get(w, 0) for w in "a great happy day not sad".split())
check("lexicon sentiment baseline", score == 1)

for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} pass")
assert all(ok for _, ok in checks)
