"""Module 7 Day 2 — Singly/doubly linked lists, sentinel, iterators.

Key ideas verified below:
- Sentinel node removes empty-list special cases for add/remove at ends.
- add_first/add_last (with tail pointer) are O(1); get(i) is O(n) — no random access.
- Insert/delete given a node reference is O(1) pointer surgery; finding it is O(n).
- Iterator protocol (__iter__/__next__) makes the list work with for/list()/sum().
- Fail-fast iterator: mutating during iteration raises instead of silently skipping.
- Reverse in place with three pointers, O(n) time O(1) extra space.
"""


class Node:
    __slots__ = ("item", "next", "prev")

    def __init__(self, item, nxt=None, prv=None):
        self.item, self.next, self.prev = item, nxt, prv


class LinkedList:
    """Doubly linked list with sentinel; sentinel.next is first, sentinel.prev is last."""

    def __init__(self):
        self.sentinel = Node(None)
        self.sentinel.next = self.sentinel.prev = self.sentinel
        self.size = 0
        self._mod_count = 0  # bumped on every structural change (fail-fast)

    def __len__(self):
        return self.size

    def _link_between(self, item, prv, nxt):
        node = Node(item, nxt, prv)
        prv.next = nxt.prev = node
        self.size += 1
        self._mod_count += 1
        return node

    def add_first(self, item):
        return self._link_between(item, self.sentinel, self.sentinel.next)

    def add_last(self, item):
        return self._link_between(item, self.sentinel.prev, self.sentinel)

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1
        self._mod_count += 1
        return node.item

    def remove_first(self):
        if self.size == 0:
            raise IndexError("remove_first from empty list")
        return self._unlink(self.sentinel.next)

    def remove_last(self):
        if self.size == 0:
            raise IndexError("remove_last from empty list")
        return self._unlink(self.sentinel.prev)

    def get(self, i):
        """O(n): walk from the nearer end."""
        if not 0 <= i < self.size:
            raise IndexError(i)
        if i < self.size // 2:
            node = self.sentinel.next
            for _ in range(i):
                node = node.next
        else:
            node = self.sentinel.prev
            for _ in range(self.size - 1 - i):
                node = node.prev
        return node.item

    def insert_after(self, node, item):
        """O(1) given the node — the whole point of a linked list."""
        return self._link_between(item, node, node.next)

    def remove_node(self, node):
        return self._unlink(node)

    def reverse(self):
        """In place: swap next/prev on every node including sentinel."""
        node = self.sentinel
        while True:
            node.next, node.prev = node.prev, node.next
            node = node.prev  # after swap, prev points to the old next
            if node is self.sentinel:
                break
        self._mod_count += 1

    def __iter__(self):
        return _Iterator(self)


class _Iterator:
    def __init__(self, lst):
        self._lst = lst
        self._node = lst.sentinel.next
        self._expected_mod = lst._mod_count

    def __iter__(self):
        return self

    def __next__(self):
        if self._expected_mod != self._lst._mod_count:
            raise RuntimeError("list mutated during iteration")
        if self._node is self._lst.sentinel:
            raise StopIteration
        item = self._node.item
        self._node = self._node.next
        return item


def checks():
    n = 0

    def ok(cond, msg):
        nonlocal n
        assert cond, msg
        n += 1

    ll = LinkedList()
    ok(len(ll) == 0 and list(ll) == [], "empty list iterates empty (sentinel)")
    for x in [1, 2, 3]:
        ll.add_last(x)
    ll.add_first(0)
    ok(list(ll) == [0, 1, 2, 3], "add_first/add_last order")
    ok(ll.get(0) == 0 and ll.get(3) == 3 and ll.get(2) == 2, "get from both ends")
    try:
        ll.get(4)
        ok(False, "get out of range must raise")
    except IndexError:
        ok(True, "get out of range raises")

    node2 = ll.sentinel.next.next.next  # node holding 2
    ok(node2.item == 2, "node reference located")
    node25 = ll.insert_after(node2, 2.5)
    ok(list(ll) == [0, 1, 2, 2.5, 3], "O(1) insert after node")
    ok(ll.remove_node(node25) == 2.5 and list(ll) == [0, 1, 2, 3], "O(1) remove node")

    ok(ll.remove_first() == 0 and ll.remove_last() == 3, "remove ends")
    ok(list(ll) == [1, 2] and len(ll) == 2, "size tracked")
    ll.add_last(3)
    ll.add_last(4)
    ll.reverse()
    ok(list(ll) == [4, 3, 2, 1], "in-place reverse")
    ll.reverse()
    ok(list(ll) == [1, 2, 3, 4], "double reverse restores")

    ok(sum(ll) == 10 and [x * x for x in ll] == [1, 4, 9, 16], "iterator protocol works with sum/comprehension")

    it = iter(ll)
    ok(next(it) == 1, "iterator yields first")
    ll.add_last(5)
    try:
        next(it)
        ok(False, "mutation during iteration must raise")
    except RuntimeError:
        ok(True, "fail-fast iterator raises on mutation")

    # Deque behaviour: alternating ends stay consistent (sentinel, no special cases)
    dq = LinkedList()
    for x in range(100):
        dq.add_last(x)
    ok([dq.remove_first() for _ in range(100)] == list(range(100)), "FIFO queue order")
    ok(len(dq) == 0, "drained to empty")
    try:
        dq.remove_first()
        ok(False, "remove from empty must raise")
    except IndexError:
        ok(True, "remove from empty raises")

    print(f"linked_list.py: {n}/{n} checks passed")
    return n


if __name__ == "__main__":
    checks()
