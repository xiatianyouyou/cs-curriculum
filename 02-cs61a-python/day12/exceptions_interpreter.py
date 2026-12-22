# CP 3.3 exceptions + 3.4 interpreters with abstraction (lexical vs dynamic scope, eval/apply)
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))

# exceptions: raise/try/except/finally, custom class, propagation
class BadPhoto(Exception): pass
def check(mouth_ok):
    if not mouth_ok: raise BadPhoto("mouth")
    return "send"
try: check(False); r="no-raise"
except BadPhoto as e: r=f"redo:{e}"
ck("custom exception caught", r=="redo:mouth")
ck("normal path", check(True)=="send")
log=[]
try:
    try: raise ValueError("x")
    finally: log.append("finally")
except ValueError: log.append("caught")
ck("finally before except", log==["finally","caught"])
def safe_div(a,b):
    try: return a/b
    except ZeroDivisionError: return None
ck("zero div handled", safe_div(1,0) is None and safe_div(6,3)==2)

# lexical scope: closure remembers defining env (day11 payoff)
def make_adder(n): return lambda x: x+n
add3=make_adder(3); n=100
ck("lexical not dynamic", add3(4)==7)

# tiny eval/apply mutual recursion with abstraction: procedures as data
class Env:
    def __init__(self,vars=(),vals=(),outer=None):
        self.frame=dict(zip(vars,vals)); self.outer=outer
    def lookup(self,s):
        if s in self.frame: return self.frame[s]
        if self.outer: return self.outer.lookup(s)
        raise NameError(s)
def ev(exp,env):
    if isinstance(exp,(int,float)): return exp
    if isinstance(exp,str): return env.lookup(exp)
    op=exp[0]
    if op=="lambda": return ("proc",exp[1],exp[2],env)   # capture env = abstraction
    if op=="if": return ev(exp[2] if ev(exp[1],env) else exp[3],env)
    fn=ev(op,env); args=[ev(a,env) for a in exp[1:]]
    return apply(fn,args)
def apply(fn,args):
    if callable(fn): return fn(*args)
    _,params,body,env=fn
    return ev(body,Env(params,args,env))
genv=Env(["+","*","-","="],[lambda a,b:a+b,lambda a,b:a*b,lambda a,b:a-b,lambda a,b:a==b])
ck("eval arith", ev(["+",1,["*",2,3]],genv)==7)
ck("lambda apply", ev([["lambda",["x"],["*", "x","x"]],9],genv)==81)
# closure: counter factory via lambda capturing n
make=ev(["lambda",["n"],["lambda",["x"],["+","x","n"]]],genv)
add10=apply(make,[10]); add20=apply(make,[20])
ck("two closures independent", apply(add10,[1])==11 and apply(add20,[1])==21)
# recursion through Y-ish self-application: fact via passing self
fact_src=["lambda",["self","n"],["if",["=","n",0],1,["*","n",["self","self",["-","n",1]]]]]
fact=ev(fact_src,genv)
ck("self-application fact(6)=720", apply(fact,[fact,6])==720)
try: ev("undefined_name",genv); ok=False
except NameError: ok=True
ck("unbound raises NameError", ok)
for n,ok in checks: print(n,"OK" if ok else "FAIL")
print(f"{sum(ok for _,ok in checks)}/{len(checks)} pass")
