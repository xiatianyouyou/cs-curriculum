"""Day17 CP 4.6/4.7 distributed & parallel computing / 分布式与并行.
Map-reduce: split data, map each shard independently, reduce partials.
Parallel hazard: shared mutable state races; a lock serializes the critical section.
Affective sync: emotion-word counts over chat shards, map-reduced."""
from collections import Counter
import threading

# --- map-reduce word count over shards ---
def map_shard(words):            # each worker counts only its shard
    return Counter(words)
def reduce_counts(partials):     # combine partials; order does not matter
    total = Counter()
    for p in partials:
        total.update(p)
    return total
def map_reduce(shards):
    return reduce_counts([map_shard(s) for s in shards])

# --- race condition, deterministically shown by interleaving read/write ---
def racy_increment(state):       # read, then write read+1: two workers both read 0
    read = state['n']
    return read + 1
def locked_increment(state, lock):
    with lock:
        state['n'] += 1

checks = []
def chk(name, cond): checks.append((name, bool(cond)))

shards = [["happy", "calm", "happy"], ["sad", "happy"], ["calm", "calm", "sad"]]
counts = map_reduce(shards)
chk("map-reduce happy=3", counts["happy"] == 3)
chk("map-reduce calm=3 sad=2", counts["calm"] == 3 and counts["sad"] == 2)
chk("shard order irrelevant", map_reduce(shards[::-1]) == counts)
chk("empty shard harmless", map_reduce([[], ["happy"]]) == Counter({"happy": 1}))
chk("single shard = plain count", map_reduce([["a", "a", "b"]]) == Counter({"a": 2, "b": 1}))

# race: both workers read 0 before either writes -> one increment lost
state = {'n': 0}
w1 = racy_increment(state); w2 = racy_increment(state)
state['n'] = w1; state['n'] = w2
chk("race loses an update (n=1 not 2)", state['n'] == 1)

# lock: many threads, exact total
state = {'n': 0}; lock = threading.Lock()
threads = [threading.Thread(target=lambda: [locked_increment(state, lock) for _ in range(1000)])
           for _ in range(8)]
for t in threads: t.start()
for t in threads: t.join()
chk("locked counter exact 8000", state['n'] == 8000)

# parallel map over shards with threads gives same result as sequential
results = [None] * len(shards)
def worker(i): results[i] = map_shard(shards[i])
ts = [threading.Thread(target=worker, args=(i,)) for i in range(len(shards))]
for t in ts: t.start()
for t in ts: t.join()
chk("threaded map = sequential", reduce_counts(results) == counts)
chk("partials are independent objects", results[0] is not results[1])

passed = sum(1 for _, ok in checks if ok)
for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
print(f"{passed}/{len(checks)} pass")
assert passed == len(checks)
