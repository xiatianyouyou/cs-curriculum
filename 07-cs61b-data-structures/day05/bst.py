"""Day05 BST: insert/search/delete, traversals, successor, range, validate, kth, LCA, degenerate vs balanced."""
import random, math
class Node:
    __slots__=("key","left","right")
    def __init__(s,k): s.key=k; s.left=s.right=None
class BST:
    def __init__(s): s.root=None; s.n=0
    def insert(s,k):
        if s.root is None: s.root=Node(k); s.n=1; return
        cur=s.root
        while True:
            if k==cur.key: return
            if k<cur.key:
                if cur.left is None: cur.left=Node(k); s.n+=1; return
                cur=cur.left
            else:
                if cur.right is None: cur.right=Node(k); s.n+=1; return
                cur=cur.right
    def __contains__(s,k):
        cur=s.root
        while cur:
            if k==cur.key: return True
            cur=cur.left if k<cur.key else cur.right
        return False
    def delete(s,k):
        def rec(node,k):
            if node is None: return None,False
            if k<node.key: node.left,d=rec(node.left,k); return node,d
            if k>node.key: node.right,d=rec(node.right,k); return node,d
            if node.left is None: return node.right,True
            if node.right is None: return node.left,True
            succ=node.right
            while succ.left: succ=succ.left
            node.key=succ.key
            node.right,_=rec(node.right,succ.key); return node,True
        s.root,d=rec(s.root,k)
        if d: s.n-=1
        return d
    def inorder(s):
        out=[]; stack=[]; cur=s.root
        while stack or cur:
            while cur: stack.append(cur); cur=cur.left
            cur=stack.pop(); out.append(cur.key); cur=cur.right
        return out
    def preorder(s):
        out=[]; stack=[s.root] if s.root else []
        while stack:
            cur=stack.pop(); out.append(cur.key)
            if cur.right: stack.append(cur.right)
            if cur.left: stack.append(cur.left)
        return out
    def height(s):
        def h(n): return -1 if n is None else 1+max(h(n.left),h(n.right))
        return h(s.root)
    def successor(s,k):
        cur=s.root; cand=None
        while cur:
            if k<cur.key: cand=cur.key; cur=cur.left
            else: cur=cur.right
        return cand
    def range_query(s,lo,hi):
        out=[]
        def rec(n):
            if n is None: return
            if lo<n.key: rec(n.left)
            if lo<=n.key<=hi: out.append(n.key)
            if n.key<hi: rec(n.right)
        rec(s.root); return out
    def kth(s,k):  # 0-indexed
        return s.inorder()[k]
    def lca(s,a,b):
        cur=s.root
        while cur:
            if a<cur.key and b<cur.key: cur=cur.left
            elif a>cur.key and b>cur.key: cur=cur.right
            else: return cur.key
        return None
def is_bst(node,lo=-math.inf,hi=math.inf):
    return node is None or (lo<node.key<hi and is_bst(node.left,lo,node.key) and is_bst(node.right,node.key,hi))
def build_balanced(sorted_keys):
    t=BST()
    def rec(lo,hi):
        if lo>hi: return None
        mid=(lo+hi)//2; node=Node(sorted_keys[mid]); node.left=rec(lo,mid-1); node.right=rec(mid+1,hi); return node
    t.root=rec(0,len(sorted_keys)-1); t.n=len(sorted_keys); return t

if __name__=="__main__":
    passed=0
    def check(name,cond):
        global passed
        assert cond,name; passed+=1; print("ok",name)
    rng=random.Random(45); keys=rng.sample(range(10000),500)
    t=BST()
    for k in keys: t.insert(k)
    check("inorder==sorted",t.inorder()==sorted(keys))
    check("contains all",all(k in t for k in keys) and 10001 not in t)
    t.insert(keys[0]); check("dup ignored",t.n==500)
    check("validate",is_bst(t.root))
    bad=Node(5); bad.left=Node(9); check("validate rejects",not is_bst(bad))
    # delete leaf/one-child/two-child/absent
    t2=BST()
    for k in [8,3,10,1,6,14,4,7,13]: t2.insert(k)
    check("preorder",t2.preorder()==[8,3,1,6,4,7,10,14,13])
    t2.delete(1); check("delete leaf",t2.inorder()==[3,4,6,7,8,10,13,14])
    t2.delete(14); check("delete one-child",t2.inorder()==[3,4,6,7,8,10,13])
    t2.delete(8); check("delete two-child succ13",t2.root.key==10 and t2.inorder()==[3,4,6,7,10,13] and is_bst(t2.root))
    check("delete absent",t2.delete(99)==False and t2.n==6)
    check("successor",t2.successor(6)==7 and t2.successor(13) is None and t2.successor(5)==6)
    check("range",t2.range_query(4,10)==[4,6,7,10])
    check("kth",t2.kth(0)==3 and t2.kth(5)==13)
    check("lca",t2.lca(3,7)==3 and t2.lca(4,13)==10)
    deg=BST()
    for k in range(100): deg.insert(k)
    bal=build_balanced(list(range(100)))
    check("degenerate height99",deg.height()==99)
    check("balanced height6",bal.height()==6 and bal.inorder()==list(range(100)))
    # random delete half
    for k in keys[:250]: t.delete(k)
    check("random delete half",t.inorder()==sorted(keys[250:]) and is_bst(t.root))
    print(f"{passed}/{passed} passed")
