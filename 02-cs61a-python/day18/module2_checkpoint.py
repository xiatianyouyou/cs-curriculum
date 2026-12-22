"""Day18 CP4.8 + Module2 checkpoint review: abstraction, OOP, streams, logic, parallel.
HCI sync: emotion-cue pipeline (lexicon score -> stream -> rule)."""
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
# data abstraction: rational via constructor/selectors only
def rat(n,d):
    import math; g=math.gcd(n,d); return (n//g,d//g)
def numer(r): return r[0]
def denom(r): return r[1]
def add_rat(a,b): return rat(numer(a)*denom(b)+numer(b)*denom(a), denom(a)*denom(b))
ck("rational abstraction 1/2+1/3=5/6", add_rat(rat(1,2),rat(1,3))==(5,6))
# higher-order + closure
def compose(f,g): return lambda x: f(g(x))
ck("compose", compose(lambda x:x+1, lambda x:x*3)(4)==13)
def counter():
    n=[0]
    def inc(): n[0]+=1; return n[0]
    return inc
c1,c2=counter(),counter(); c1();c1(); ck("closures independent", (c1(),c2())==(3,1))
# OOP dispatch
class Account:
    def __init__(self,bal): self.bal=bal
    def withdraw(self,amt):
        if amt>self.bal: return "insufficient"
        self.bal-=amt; return self.bal
a=Account(100); ck("OOP state+message", (a.withdraw(30),a.withdraw(90))==(70,"insufficient"))
# streams/generators lazy
def fibs():
    x,y=0,1
    while True: yield x; x,y=y,x+y
g=fibs(); ck("lazy fib prefix", [next(g) for _ in range(7)]==[0,1,1,2,3,5,8])
# recursion/tree
def tree_sum(t): return t if isinstance(t,int) else sum(tree_sum(x) for x in t)
ck("tree recursion", tree_sum([1,[2,3],[4,[5]]])==15)
# tail recursion accumulator
def fact(n,acc=1): return acc if n==0 else fact(n-1,acc*n)
ck("tail fact", fact(10)==3628800)
# logic-style query (declarative)
facts={("smile","calm"),("slow_speech","calm"),("frown","tense")}
ck("emotion-cue query (HCI sync)", {s for cue,s in facts if cue in ("smile","slow_speech")}=={"calm"})
# map-reduce sentiment
shards=[["happy","sad"],["happy","happy"],[]]
from collections import Counter
total=Counter()
for s in shards: total.update(Counter(s))
ck("map-reduce sentiment counts", total==Counter({"happy":3,"sad":1}))
# interpreter mini eval
def ev(expr,env):
    if isinstance(expr,(int,float)): return expr
    if isinstance(expr,str): return env[expr]
    op,*args=expr; vals=[ev(x,env) for x in args]
    return {"+":lambda:sum(vals),"*":lambda:vals[0]*vals[1]}[op]()
ck("mini eval/apply", ev(("+",("*",3,4),"x"),{"x":5})==17)
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} pass")
assert all(ok for _,ok in checks)
