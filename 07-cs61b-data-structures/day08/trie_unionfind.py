"""Day08 Trie & Union-Find / Trie前缀树与并查集 (CS61B)."""
from collections import defaultdict

class TrieNode:
    __slots__ = ("children", "is_end", "count")
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0  # words passing through

class Trie:
    """Prefix tree: lookup cost O(word length), independent of dictionary size.
    Shared prefixes share nodes, so memory ~ total distinct prefixes."""
    def __init__(self):
        self.root = TrieNode()
        self.size = 0
        self.nodes = 1

    def insert(self, word):
        node = self.root
        node.count += 1
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
                self.nodes += 1
            node = node.children[ch]
            node.count += 1
        if not node.is_end:
            node.is_end = True
            self.size += 1

    def _walk(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def count_prefix(self, prefix):
        node = self._walk(prefix)
        return node.count if node else 0

    def autocomplete(self, prefix, limit=10):
        node = self._walk(prefix)
        if node is None:
            return []
        out = []
        def dfs(n, path):
            if len(out) >= limit:
                return
            if n.is_end:
                out.append(path)
            for ch in sorted(n.children):
                dfs(n.children[ch], path + ch)
        dfs(node, prefix)
        return out

    def delete(self, word):
        if not self.search(word):
            return False
        def rec(node, i):
            node.count -= 1
            if i == len(word):
                node.is_end = False
            else:
                child = node.children[word[i]]
                if rec(child, i + 1):
                    del node.children[word[i]]
                    self.nodes -= 1
            return node.count == 0 and node is not self.root
        rec(self.root, 0)
        self.size -= 1
        return True


class UnionFind:
    """Disjoint set union: path compression + union by size.
    Amortized almost O(1) per op (inverse Ackermann alpha(n) <= 4 in practice)."""
    def __init__(self, n):
        self.parent = list(range(n))
        self.sz = [1] * n
        self.components = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # path compression
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.sz[ra] < self.sz[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.sz[ra] += self.sz[rb]
        self.components -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def kruskal(n, edges):
    """MST via union-find: sort edges, add if it joins two components."""
    uf = UnionFind(n)
    total, chosen = 0, []
    for w, u, v in sorted(edges):
        if uf.union(u, v):
            total += w
            chosen.append((w, u, v))
            if len(chosen) == n - 1:
                break
    return total, chosen


def main():
    checks = []
    def ck(name, cond):
        checks.append((name, bool(cond)))
        print(("PASS" if cond else "FAIL"), name)

    t = Trie()
    for w in ["apple", "app", "application", "apply", "banana", "band", "can"]:
        t.insert(w)
    ck("search exact", t.search("app") and t.search("apple"))
    ck("prefix is not word", not t.search("appl") and t.starts_with("appl"))
    ck("missing", not t.search("apples") and not t.starts_with("z"))
    ck("count_prefix app=4", t.count_prefix("app") == 4)
    ck("count_prefix ban=2", t.count_prefix("ban") == 2)
    ck("autocomplete app", t.autocomplete("app") == ["app", "apple", "application", "apply"])
    ck("autocomplete limit", t.autocomplete("app", 2) == ["app", "apple"])
    # shared prefixes: 7 words, distinct prefixes far fewer than total chars
    total_chars = sum(len(w) for w in ["apple","app","application","apply","banana","band","can"])
    print(f"nodes={t.nodes} total_chars={total_chars} size={t.size}")
    ck("prefix sharing saves nodes", t.nodes - 1 < total_chars)
    ck("delete app keeps apple", t.delete("app") and not t.search("app") and t.search("apple"))
    ck("delete missing False", not t.delete("app"))
    ck("count after delete", t.count_prefix("app") == 3)
    t.insert("app")
    ck("reinsert", t.search("app") and t.size == 7)

    uf = UnionFind(10)
    ck("initial components", uf.components == 10)
    for a, b in [(0,1),(1,2),(3,4),(5,6),(6,7),(7,8)]:
        uf.union(a, b)
    ck("components after unions", uf.components == 4)
    ck("connected transitive", uf.connected(0, 2) and uf.connected(5, 8))
    ck("not connected", not uf.connected(0, 3) and not uf.connected(2, 9))
    ck("redundant union False", not uf.union(0, 2) and uf.components == 4)
    uf.union(2, 3)
    ck("merge components", uf.components == 3 and uf.connected(0, 4))
    # path compression: after find, nodes point near root (depth <=2)
    depth = max(0 if uf.parent[i] == i else 1 + (uf.parent[uf.parent[i]] != uf.parent[i]) for i in range(10))
    print("max depth after compression ~", depth, "parents", uf.parent)
    ck("compressed shallow", depth <= 2)

    # Kruskal on a small graph, MST weight known by hand
    edges = [(1,0,1),(3,0,2),(2,1,2),(4,1,3),(5,2,3),(6,3,4),(7,2,4)]
    total, chosen = kruskal(5, edges)
    print("mst", total, chosen)
    ck("kruskal mst weight 13", total == 13 and len(chosen) == 4)

    passed = sum(c for _, c in checks)
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    main()
