"""Day 46 / Module 7 day06: AVL balanced BST -- rotations keep height O(log n).
Red-black idea noted in notes.md; AVL implemented and verified here."""
import math, random

class Node:
    __slots__ = ("key", "left", "right", "height")
    def __init__(self, key):
        self.key, self.left, self.right, self.height = key, None, None, 1

def h(n): return n.height if n else 0
def upd(n): n.height = 1 + max(h(n.left), h(n.right)); return n
def bf(n): return h(n.left) - h(n.right) if n else 0

def rot_right(y):            # LL case: left child x becomes new root
    x, t = y.left, y.left.right
    x.right, y.left = y, t
    upd(y); return upd(x)

def rot_left(x):             # RR case
    y, t = x.right, x.right.left
    y.left, x.right = x, t
    upd(x); return upd(y)

def rebalance(n):
    upd(n); b = bf(n)
    if b > 1:                # left-heavy
        if bf(n.left) < 0: n.left = rot_left(n.left)   # LR
        return rot_right(n)                             # LL
    if b < -1:               # right-heavy
        if bf(n.right) > 0: n.right = rot_right(n.right)  # RL
        return rot_left(n)                              # RR
    return n

def insert(n, key):
    if n is None: return Node(key)
    if key < n.key: n.left = insert(n.left, key)
    elif key > n.key: n.right = insert(n.right, key)
    else: return n           # duplicate: no change
    return rebalance(n)

def delete(n, key):
    if n is None: return None
    if key < n.key: n.left = delete(n.left, key)
    elif key > n.key: n.right = delete(n.right, key)
    else:
        if n.left is None: return n.right
        if n.right is None: return n.left
        succ = n.right
        while succ.left: succ = succ.left
        n.key = succ.key
        n.right = delete(n.right, succ.key)
    return rebalance(n)

def inorder(n, out=None):
    out = [] if out is None else out
    if n: inorder(n.left, out); out.append(n.key); inorder(n.right, out)
    return out

def contains(n, key):
    while n:
        if key == n.key: return True
        n = n.left if key < n.key else n.right
    return False

def check_avl(n):
    """Return (ok, height): BST order via inorder checked separately;
    here every |bf|<=1 and stored heights are honest."""
    if n is None: return True, 0
    lok, lh = check_avl(n.left); rok, rh = check_avl(n.right)
    ok = lok and rok and abs(lh - rh) <= 1 and n.height == 1 + max(lh, rh)
    return ok, 1 + max(lh, rh)

def build(keys):
    root = None
    for k in keys: root = insert(root, k)
    return root

if __name__ == "__main__":
    checks = []
    def ck(name, cond): checks.append((name, bool(cond)))

    # Four rotation cases, each ends with middle key as root
    ck("LL 30,20,10 -> root20", build([30,20,10]).key == 20)
    ck("RR 10,20,30 -> root20", build([10,20,30]).key == 20)
    ck("LR 30,10,20 -> root20", build([30,10,20]).key == 20)
    ck("RL 10,30,20 -> root20", build([10,30,20]).key == 20)

    # Sorted insertion: plain BST degenerates to height 99 (day05); AVL stays log
    root = build(range(100))
    ck("sorted 0..99 inorder", inorder(root) == list(range(100)))
    ck(f"sorted height {h(root)} <= 10", h(root) <= 10)
    ck("sorted AVL valid", check_avl(root)[0])
    bound = 1.4405 * math.log2(102) - 0.3277
    ck(f"height <= AVL bound {bound:.2f}", h(root) <= math.floor(bound) + 1)

    # Reverse sorted too
    root = build(range(99, -1, -1))
    ck("reverse inorder+valid+height", inorder(root) == list(range(100))
       and check_avl(root)[0] and h(root) <= 10)

    # Random insert/delete churn keeps invariants
    rng = random.Random(46); keys = rng.sample(range(5000), 1000)
    root = build(keys)
    ck("random1000 inorder", inorder(root) == sorted(keys))
    ck("random1000 valid", check_avl(root)[0])
    ck(f"random1000 height {h(root)} <= 15", h(root) <= 15)
    for k in keys[::2]: root = delete(root, k)
    ck("delete half inorder", inorder(root) == sorted(keys[1::2]))
    ck("delete half valid", check_avl(root)[0])
    ck("contains present/absent", contains(root, keys[1]) and not contains(root, keys[0]))

    # Duplicates and deleting absent keys are no-ops
    r2 = build([5, 3, 8, 3, 5]); r2 = delete(r2, 99)
    ck("dup+absent-delete no-op", inorder(r2) == [3, 5, 8] and check_avl(r2)[0])

    # Delete down to empty, rebalancing all the way
    root = build(range(50))
    for k in range(50): root = delete(root, k)
    ck("delete all -> empty", root is None)

    # Rotation preserves inorder (order invariant) on a hand case
    before = inorder(build([40, 20, 60, 10, 30, 25]))
    ck("inorder preserved through rotations", before == [10, 20, 25, 30, 40, 60])

    for name, ok in checks: print(("PASS " if ok else "FAIL ") + name)
    print(f"{sum(ok for _, ok in checks)}/{len(checks)}")
    assert all(ok for _, ok in checks)
