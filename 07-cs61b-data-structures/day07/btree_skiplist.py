"""Day07: B-tree (max 3 keys/node, CS61B 2-3-4 style) insert/search/delete + skip list.

Delete (added 2026-12-23, clearing the day47-50 outstanding item) follows the
CLRS t=2 scheme: before descending into a child holding only 1 key, fill it by
borrowing a key through the parent from a sibling with >=2 keys, or merging it
with a sibling and the separating parent key. That guarantees no node underflows,
and the root is the only place height can shrink.
"""
import random

class Node:
    __slots__ = ("keys", "children")
    def __init__(self, keys=None, children=None):
        self.keys = keys or []
        self.children = children or []  # empty => leaf

class BTree:
    MAX = 3  # split when a node would hold 4 keys
    def __init__(self):
        self.root = Node()
    def search(self, k):
        n = self.root
        while True:
            if k in n.keys: return True
            if not n.children: return False
            i = 0
            while i < len(n.keys) and k > n.keys[i]: i += 1
            n = n.children[i]
    def insert(self, k):
        if self.search(k): return
        up = self._ins(self.root, k)
        if up:  # root split: tree grows one level, only way height increases
            mid, left, right = up
            self.root = Node([mid], [left, right])
    def _ins(self, n, k):
        if not n.children:
            n.keys = sorted(n.keys + [k])
        else:
            i = 0
            while i < len(n.keys) and k > n.keys[i]: i += 1
            up = self._ins(n.children[i], k)
            if up:
                mid, left, right = up
                n.keys.insert(i, mid)
                n.children[i:i+1] = [left, right]
        if len(n.keys) <= self.MAX: return None
        # split 4 keys: middle (index1... use index2? promote keys[1] or [2]) promote keys[2]? keep both sides >=1
        mid = n.keys[1]
        left = Node(n.keys[:1], n.children[:2])
        right = Node(n.keys[2:], n.children[2:])
        return mid, left, right
    # ---- delete ----
    def delete(self, k):
        if not self.search(k): return False
        self._delete(self.root, k)
        if not self.root.keys and self.root.children:  # root merged away: shrink
            self.root = self.root.children[0]
        return True
    def _delete(self, n, k):
        i = 0
        while i < len(n.keys) and k > n.keys[i]: i += 1
        if i < len(n.keys) and n.keys[i] == k:
            if not n.children:
                n.keys.pop(i)
            else:
                left, right = n.children[i], n.children[i+1]
                if len(left.keys) >= 2:      # replace with predecessor, delete it below
                    pred = self._extreme(left, last=True)
                    n.keys[i] = pred; self._delete(left, pred)
                elif len(right.keys) >= 2:   # symmetric: successor
                    succ = self._extreme(right, last=False)
                    n.keys[i] = succ; self._delete(right, succ)
                else:                        # both minimal: merge k down, delete inside
                    self._merge(n, i); self._delete(n.children[i], k)
        else:
            if not n.children: return
            if len(n.children[i].keys) == 1:  # fill before descending: no underflow below
                i = self._fill(n, i)
            self._delete(n.children[i], k)
    def _extreme(self, n, last):
        while n.children: n = n.children[-1] if last else n.children[0]
        return n.keys[-1] if last else n.keys[0]
    def _merge(self, n, i):
        """Merge children[i], keys[i], children[i+1] into children[i]."""
        left, right = n.children[i], n.children[i+1]
        left.keys = left.keys + [n.keys[i]] + right.keys
        left.children = left.children + right.children
        n.keys.pop(i); n.children.pop(i+1)
    def _fill(self, n, i):
        """Give children[i] a second key; return its (possibly shifted) index."""
        if i > 0 and len(n.children[i-1].keys) >= 2:      # borrow from left sibling
            child, sib = n.children[i], n.children[i-1]
            child.keys.insert(0, n.keys[i-1])
            n.keys[i-1] = sib.keys.pop()
            if sib.children: child.children.insert(0, sib.children.pop())
            return i
        if i < len(n.keys) and len(n.children[i+1].keys) >= 2:  # borrow from right
            child, sib = n.children[i], n.children[i+1]
            child.keys.append(n.keys[i])
            n.keys[i] = sib.keys.pop(0)
            if sib.children: child.children.append(sib.children.pop(0))
            return i
        if i < len(n.keys):                               # merge with right sibling
            self._merge(n, i); return i
        self._merge(n, i-1); return i-1                   # merge into left sibling
    def inorder(self, n=None):
        n = self.root if n is None else n
        if not n.children: return list(n.keys)
        out = []
        for i, c in enumerate(n.children):
            out += self.inorder(c)
            if i < len(n.keys): out.append(n.keys[i])
        return out
    def height(self, n=None):
        n = self.root if n is None else n
        return 0 if not n.children else 1 + self.height(n.children[0])
    def check(self, n=None, lo=float("-inf"), hi=float("inf"), depth=0, leaves=None):
        n = self.root if n is None else n
        leaves = [] if leaves is None else leaves
        assert n.keys == sorted(n.keys) and len(n.keys) <= self.MAX
        assert all(lo < k < hi for k in n.keys)
        if n is not self.root: assert len(n.keys) >= 1
        if not n.children:
            leaves.append(depth)
        else:
            assert len(n.children) == len(n.keys) + 1
            bounds = [lo] + n.keys + [hi]
            for i, c in enumerate(n.children):
                self.check(c, bounds[i], bounds[i+1], depth+1, leaves)
        if n is self.root:
            assert len(set(leaves)) <= 1, "all leaves same depth"
        return True

class SkipList:
    """Probabilistic layers: each node promoted with p=1/2 per level."""
    def __init__(self, seed=0):
        self.rng = random.Random(seed)
        self.head = [None] * 32  # head[l] = first node at level l; node = [key, nexts list]
        self.levels = 1
    def _rand_level(self):
        lv = 1
        while lv < 32 and self.rng.random() < 0.5: lv += 1
        return lv
    def search(self, k):
        cur = None  # None = head sentinel
        for lv in range(self.levels - 1, -1, -1):
            nxt = self.head[lv] if cur is None else cur[1][lv]
            while nxt is not None and nxt[0] < k:
                cur, nxt = nxt, nxt[1][lv]
            if nxt is not None and nxt[0] == k: return True
        return False
    def insert(self, k):
        if self.search(k): return
        update = [None] * 32
        cur = None
        for lv in range(self.levels - 1, -1, -1):
            nxt = self.head[lv] if cur is None else cur[1][lv]
            while nxt is not None and nxt[0] < k:
                cur, nxt = nxt, nxt[1][lv]
            update[lv] = cur
        lv_new = self._rand_level()
        if lv_new > self.levels:
            for lv in range(self.levels, lv_new): update[lv] = None
            self.levels = lv_new
        node = [k, [None] * lv_new]
        for lv in range(lv_new):
            pred = update[lv]
            node[1][lv] = self.head[lv] if pred is None else pred[1][lv]
            if pred is None: self.head[lv] = node
            else: pred[1][lv] = node
    def to_list(self):
        out, cur = [], self.head[0]
        while cur is not None:
            out.append(cur[0]); cur = cur[1][0]
        return out

def main():
    passed = 0
    def ok(cond, msg):
        nonlocal passed
        assert cond, msg; passed += 1; print("ok", msg)

    t = BTree()
    for k in range(100): t.insert(k)
    ok(t.inorder() == list(range(100)), "btree inorder 0..99 sorted insertion")
    ok(t.check(), "btree invariants (<=3 keys, bounds, leaves same depth)")
    ok(t.height() <= 5, f"btree height {t.height()} <=5 for 100 keys (fanout beats binary)")
    ok(all(t.search(k) for k in range(100)), "btree finds all 100")
    ok(not t.search(100) and not t.search(-1), "btree misses absent keys")
    t2 = BTree()
    rng = random.Random(7); keys = rng.sample(range(10000), 1000)
    for k in keys: t2.insert(k)
    ok(t2.inorder() == sorted(keys), "btree random 1000 inorder sorted")
    ok(t2.check(), "btree random invariants hold")
    ok(t2.height() <= 7, f"btree height {t2.height()} <=7 for 1000 keys")
    t2.insert(keys[0]); ok(len(t2.inorder()) == 1000, "btree duplicate insert is no-op")
    # disk argument: fanout 4 vs 2 -> height log_4 n vs log_2 n
    import math
    ok(math.log(10**6, 4) < math.log(10**6, 2) / 1.9, "fanout halves height: log4(1e6)~10 vs log2~20 page reads")

    # ---- delete: borrow, merge, root shrink, delete-to-empty ----
    td = BTree()
    for k in range(100): td.insert(k)
    ok(td.delete(999) is False and td.inorder() == list(range(100)), "btree delete absent is no-op")
    h_before = td.height()
    for k in range(0, 100, 2): assert td.delete(k)
    ok(td.inorder() == list(range(1, 100, 2)) and td.check(), "btree delete evens: odds remain, invariants hold")
    ok(not any(td.search(k) for k in range(0, 100, 2)), "btree deleted keys not found")
    for k in range(1, 100, 2): assert td.delete(k)
    ok(td.inorder() == [] and td.height() == 0 and td.check(), f"btree delete-to-empty: height {h_before}->0, root shrank")
    tr = BTree(); rng2 = random.Random(42); keys2 = rng2.sample(range(100000), 2000)
    for k in keys2: tr.insert(k)
    order = keys2[:]; rng2.shuffle(order); remaining = set(keys2)
    for step, k in enumerate(order):
        assert tr.delete(k); remaining.discard(k)
        if step % 200 == 0:
            assert tr.inorder() == sorted(remaining) and tr.check(), f"random delete step {step}"
    ok(tr.inorder() == [] and tr.check(), "btree random 2000 insert+delete-all, checked every 200")
    for k in range(50): tr.insert(k)  # tree still usable after emptying
    ok(tr.inorder() == list(range(50)) and tr.check(), "btree reinsert after empty works")

    s = SkipList(seed=1)
    for k in range(200): s.insert(k)
    ok(s.to_list() == list(range(200)), "skiplist level0 sorted 0..199")
    ok(all(s.search(k) for k in range(200)), "skiplist finds all")
    ok(not s.search(999), "skiplist misses absent")
    s.insert(42); ok(len(s.to_list()) == 200, "skiplist duplicate no-op")
    ok(2 <= s.levels <= 20, f"skiplist levels={s.levels} ~log2(200)")
    # expected fraction at level>=2 is 1/2, >=3 is 1/4 (geometric heights)
    counts = [0]*6; cur = s.head[0]
    while cur is not None:
        for lv in range(min(len(cur[1]), 6)): counts[lv] += 1
        cur = cur[1][0]
    ok(60 < counts[1] < 140, f"~half promoted to level2: {counts[1]}/200")
    ok(counts[2] < counts[1], f"geometric decay {counts[:4]}")
    print(f"ALL {passed} PASSED")

if __name__ == "__main__":
    main()
