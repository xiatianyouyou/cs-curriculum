"""Day 6 — Composing Programs 2.3 Sequences / 序列.
Lists, tuples, ranges, sequence processing (map/filter/reduce via comprehensions),
strings as sequences, trees, and linked lists built on the Day 5 pair abstraction.
列表、元组、range、序列处理、字符串、树，以及用第5天 pair 抽象搭的链表。
"""

passed = 0
failed = []


def check(name, cond):
    global passed
    if cond:
        passed += 1
    else:
        failed.append(name)


# --- 2.3.1 Lists / 列表: length, indexing (incl. negative), slicing, concatenation, repetition
digits = [1, 8, 2, 8]
check("len", len(digits) == 4)
check("index", digits[0] == 1 and digits[-1] == 8)
check("slice", digits[1:3] == [8, 2] and digits[:2] == [1, 8] and digits[2:] == [2, 8])
check("concat", [2, 7] + digits * 2 == [2, 7, 1, 8, 2, 8, 1, 8, 2, 8])
check("membership", 8 in digits and 5 not in digits)
nested = [[1, 2], [3, 4]]
check("nested", nested[1][0] == 3 and len(nested) == 2)

# --- 2.3.2 Sequence iteration / 迭代: for over values, unpacking, range
pairs = [(1, 2), (2, 2), (2, 3), (4, 4)]
same_count = sum(1 for x, y in pairs if x == y)
check("unpack count", same_count == 2)
check("range sum", sum(range(1, 101)) == 5050)
check("range step", list(range(0, 10, 3)) == [0, 3, 6, 9])
check("range is lazy sequence", len(range(10 ** 9)) == 10 ** 9 and range(10 ** 9)[5] == 5)

# --- 2.3.3 Sequence processing / 序列处理: map, filter, reduce patterns
def divisors(n):
    return [x for x in range(1, n) if n % x == 0]


check("divisors 12", divisors(12) == [1, 2, 3, 4, 6])
check("perfect numbers", [n for n in range(1, 1000) if sum(divisors(n)) == n] == [6, 28, 496])

def count(s, value):
    """Count occurrences — the book's sequence-processing example."""
    total = 0
    for element in s:
        if element == value:
            total += 1
    return total


check("count", count([1, 2, 1, 2, 1], 1) == 3 and count("banana", "a") == 3)

# Higher-order versions tie back to Day 3 / 高阶函数版，呼应第3天
def map_to_list(fn, s):
    return [fn(x) for x in s]


def filter_to_list(pred, s):
    return [x for x in s if pred(x)]


def reduce(fn, s, initial):
    result = initial
    for x in s:
        result = fn(result, x)
    return result


check("map/filter/reduce",
      reduce(lambda a, b: a + b, filter_to_list(lambda x: x % 2 == 0,
             map_to_list(lambda x: x * x, range(1, 11))), 0) == 4 + 16 + 36 + 64 + 100)

# --- 2.3.4 Sequence abstraction / 序列抽象: one interface, many types
def sum_below(n):
    return sum(range(n))


check("sum_below", sum_below(5) == 10)
# count works on list and string alike — abstraction over sequence type
check("count abstraction", count((1, 1, 2), 1) == 2 and count(range(10), 7) == 1)

# --- 2.3.5 Strings / 字符串: sequences of characters, but elements are strings
check("string index/slice", "Berkeley"[0] == "B" and "Berkeley"[1:5] == "erke")
check("string membership is substring", "here" in "Where's Waldo?" and "waldo" not in "Where's Waldo?")
check("string to list", list("abc") == ["a", "b", "c"])

# --- 2.3.7 Trees / 树: label + branches, built from lists (closure property again)
def tree(label, branches=[]):
    for branch in branches:
        assert is_tree(branch)
    return [label] + list(branches)


def label(t):
    return t[0]


def branches(t):
    return t[1:]


def is_tree(t):
    if type(t) != list or len(t) == 0:
        return False
    return all(is_tree(b) for b in t[1:])


def is_leaf(t):
    return not branches(t)


t = tree(3, [tree(1), tree(2, [tree(1), tree(1)])])
check("tree structure", label(t) == 3 and label(branches(t)[1]) == 2 and is_leaf(branches(t)[0]))


def count_leaves(t):
    if is_leaf(t):
        return 1
    return sum(count_leaves(b) for b in branches(t))


def tree_sum(t):
    return label(t) + sum(tree_sum(b) for b in branches(t))


def tree_map(fn, t):
    return tree(fn(label(t)), [tree_map(fn, b) for b in branches(t)])


check("count_leaves", count_leaves(t) == 3)
check("tree_sum", tree_sum(t) == 8)
check("tree_map", tree_sum(tree_map(lambda x: x * x, t)) == 9 + 1 + 4 + 1 + 1)

# --- 2.3.8 Linked lists / 链表: recursive pairs, empty = 'empty'
empty = "empty"


def is_link(s):
    return s == empty or (len(s) == 2 and is_link(s[1]))


def link(first, rest):
    assert is_link(rest)
    return [first, rest]


def first(s):
    return s[0]


def rest(s):
    return s[1]


def link_len(s):
    return 0 if s == empty else 1 + link_len(rest(s))


def link_get(s, i):
    return first(s) if i == 0 else link_get(rest(s), i - 1)


def extend_link(s, t):
    """Concatenate: copy s, share t (the book's extend_link)."""
    return t if s == empty else link(first(s), extend_link(rest(s), t))


four = link(1, link(2, link(3, link(4, empty))))
check("link basics", is_link(four) and link_len(four) == 4 and link_get(four, 2) == 3)
joined = extend_link(link(0, empty), four)
check("extend_link", link_len(joined) == 5 and link_get(joined, 4) == 4 and rest(joined) is four)

print(f"{passed} passed, {len(failed)} failed: {failed}")
assert not failed
