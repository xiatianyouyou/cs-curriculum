# CP 3.1/3.2: a tiny Scheme evaluator — expressions, special forms, lambda/let, recursion
import math, operator
def tokenize(s): return s.replace('(',' ( ').replace(')',' ) ').split()
def parse(toks):
    t=toks.pop(0)
    if t=='(':
        lst=[]
        while toks[0]!=')': lst.append(parse(toks))
        toks.pop(0); return lst
    try: return int(t)
    except ValueError:
        try: return float(t)
        except ValueError: return t
class Env(dict):
    def __init__(self,parent=None): self.parent=parent
    def find(self,k):
        return self if k in self else self.parent.find(k)
def make_global():
    e=Env(); e.update({'+':lambda *a:sum(a),'-':lambda a,*b:a-sum(b) if b else -a,
      '*':lambda *a:math.prod(a),'/':operator.truediv,'=':operator.eq,'<':operator.lt,'>':operator.gt,
      'cons':lambda a,b:(a,b),'car':lambda p:p[0],'cdr':lambda p:p[1],'null?':lambda x:x is None,'list':lambda *a: list(a)})
    return e
def ev(x,env):
    if isinstance(x,(int,float)): return x
    if isinstance(x,str): return env.find(x)[x]
    op=x[0]
    if op=='quote': return x[1]
    if op=='if': return ev(x[2],env) if ev(x[1],env) else ev(x[3],env)
    if op=='define': env[x[1]]=ev(x[2],env); return x[1]
    if op=='lambda': return lambda *args: ev(x[2], bind(x[1],args,env))
    if op=='let':
        names=[b[0] for b in x[1]]; vals=[ev(b[1],env) for b in x[1]]
        return ev(x[2], bind(names,vals,env))
    if op=='cond':
        for test,expr in x[1:]:
            if test=='else' or ev(test,env): return ev(expr,env)
    f=ev(op,env); return f(*[ev(a,env) for a in x[1:]])
def bind(names,args,parent):
    e=Env(parent); e.update(zip(names,args)); return e
def run(s,env): return ev(parse(tokenize(s)),env)
env=make_global(); checks=[]
def ck(name,got,want): checks.append((name,got==want,got))
ck("arith prefix", run("(+ (* 3 4) (- 10 2))",env), 20)
ck("quote", run("(quote hello)",env), "hello")
ck("if", run("(if (< 1 2) 10 20)",env), 10)
run("(define square (lambda (x) (* x x)))",env); ck("lambda define", run("(square 9)",env), 81)
ck("let", run("(let ((a 3) (b 4)) (+ (square a) (square b)))",env), 25)
ck("cond", run("(cond ((> 1 2) 1) ((< 1 2) 2) (else 3))",env), 2)
run("(define fact (lambda (n) (if (= n 0) 1 (* n (fact (- n 1))))))",env)
ck("recursion fact", run("(fact 6)",env), 720)
run("(define fib (lambda (n) (cond ((= n 0) 0) ((= n 1) 1) (else (+ (fib (- n 1)) (fib (- n 2)))))))",env)
ck("fib", run("(fib 10)",env), 55)
ck("closure counter-ish adder", run("((lambda (n) ((lambda (x) (+ x n)) 5)) 10)",env), 15)
ck("cons/car/cdr", run("(car (cdr (cons 1 (cons 2 (cons 3 0)))))",env), 2)
ck("list", run("(list 1 2 3)",env), [1,2,3])
for n,ok,g in checks: print(("PASS " if ok else f"FAIL {g} ")+n)
print(f"{sum(o for _,o,_ in checks)}/{len(checks)} pass")
assert all(o for _,o,_ in checks)
