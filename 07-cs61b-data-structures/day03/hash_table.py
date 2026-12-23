"""Module 7 Day 3: hash table with separate chaining + resizing.

Idea: hash(key) -> bucket index; collisions share a bucket (chain).
Average O(1) put/get/remove when load factor stays bounded; resizing
(rehashing into double capacity) keeps chains short. Worst case O(n)
if every key collides (bad hash / adversarial keys).
"""

class HashMap:
    def __init__(self, capacity=8, max_load=0.75):
        self.capacity = capacity
        self.max_load = max_load
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    @staticmethod
    def _hash(key):
        # Deterministic hash: ints hash to themselves (so 0,8,16 collide
        # at capacity 8 -- used in tests); strings use polynomial rolling.
        if isinstance(key, int):
            return key
        h = 0
        for ch in str(key):
            h = h * 31 + ord(ch)
        return h

    def _index(self, key):
        return self._hash(key) % self.capacity

    @property
    def load_factor(self):
        return self.size / self.capacity

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1
        if self.load_factor > self.max_load:
            self._resize(self.capacity * 2)

    def get(self, key, default=None):
        for k, v in self.buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def remove(self, key):
        bucket = self.buckets[self._index(key)]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return v
        raise KeyError(key)

    def __contains__(self, key):
        return any(k == key for k, _ in self.buckets[self._index(key)])

    def __len__(self):
        return self.size

    def _resize(self, new_capacity):
        old = [pair for bucket in self.buckets for pair in bucket]
        self.capacity = new_capacity
        self.buckets = [[] for _ in range(new_capacity)]
        self.size = 0
        for k, v in old:
            # insert directly; load factor only drops, no recursive resize
            self.buckets[self._index(k)].append([k, v])
            self.size += 1

    def max_chain(self):
        return max(len(b) for b in self.buckets)


def run_tests():
    checks = []
    def check(name, cond):
        checks.append((name, bool(cond)))

    m = HashMap()
    check("empty len", len(m) == 0)
    check("missing get default", m.get("nope") is None)
    m.put("apple", 1); m.put("banana", 2); m.put("cherry", 3)
    check("get values", (m.get("apple"), m.get("banana"), m.get("cherry")) == (1, 2, 3))
    m.put("apple", 10)
    check("overwrite keeps size", m.get("apple") == 10 and len(m) == 3)
    check("contains", "banana" in m and "durian" not in m)
    check("remove returns value", m.remove("banana") == 2 and len(m) == 2)
    try:
        m.remove("banana"); check("remove missing raises", False)
    except KeyError:
        check("remove missing raises", True)

    # collisions: 0, 8, 16 all land in bucket 0 at capacity 8
    c = HashMap(capacity=8)
    for k in (0, 8, 16):
        c.put(k, k * 100)
    check("colliding keys coexist", [c.get(k) for k in (0, 8, 16)] == [0, 800, 1600])
    check("chain length 3", c.max_chain() == 3)

    # resize: inserting past load 0.75 doubles capacity, all keys survive
    r = HashMap(capacity=8)
    for i in range(100):
        r.put(i, i * i)
    check("grew capacity", r.capacity >= 128)
    check("load bounded", r.load_factor <= 0.75)
    check("all 100 survive resize", all(r.get(i) == i * i for i in range(100)))
    check("chains stay short", r.max_chain() <= 4)

    # string keys at scale + delete half
    s = HashMap()
    for i in range(200):
        s.put(f"key{i}", i)
    for i in range(0, 200, 2):
        s.remove(f"key{i}")
    check("string keys after deletes",
          len(s) == 100 and all(s.get(f"key{i}") == i for i in range(1, 200, 2)))

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    run_tests()
