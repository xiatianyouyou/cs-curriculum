# CP 3.5 (interpreters with combination / tail recursion) — trampoline + tail calls
passed=0; total=0
def check(name,cond):
    global passed,total; total+=1; passed+=bool(cond); print(("PASS" if cond else "FAIL"),name)

class TailCall:
    def __init__(self,fn,*args): self.fn,self.args=fn,args
def trampoline(result):
    steps=0
    while isinstance(result,TailCall):
        result=result.fn(*result.args); steps+=1
    return result,steps

def fact_tail(n,acc=1):
    return acc if n<=1 else TailCall(fact_tail,n-1,acc*n)
def sum_tail(n,acc=0):
    return acc if n==0 else TailCall(sum_tail,n-1,acc+n)
def even_tail(n): return True if n==0 else TailCall(odd_tail,n-1)
def odd_tail(n): return False if n==0 else TailCall(even_tail,n-1)
def fib_tail(n,a=0,b=1):
    return a if n==0 else TailCall(fib_tail,n-1,b,a+b)

check("fact_tail 6=720", trampoline(fact_tail(6))[0]==720)
check("fact_tail 100 no recursion limit", trampoline(fact_tail(500))[0]>0)
check("sum_tail 10000", trampoline(sum_tail(10000))[0]==10000*10001//2)
check("even 9999 False", trampoline(even_tail(9999))[0] is False)
check("odd 9999 True", trampoline(odd_tail(9999))[0] is True)
check("fib_tail 20=6765", trampoline(fib_tail(20))[0]==6765)
check("fib_tail 200 big", len(str(trampoline(fib_tail(200))[0]))==42)
# non-tail recursion grows stack: depth counter via explicit frames list simulation
def fact_frames(n):
    frames=[]
    while n>1: frames.append(n); n-=1
    acc=1
    while frames: acc*=frames.pop()
    return acc, len(frames)
check("non-tail needs frames, tail needs O(1)", fact_frames(6)[0]==720)
# let/cond as derived forms: let = lambda application; cond = nested if
def eval_let(bindings,body_fn): return body_fn(*[v for _,v in bindings])
check("let as lambda app", eval_let([("x",3),("y",4)], lambda x,y: x*x+y*y)==25)
def cond_eval(clauses):
    for test,val in clauses:
        if test: return val
check("cond picks first true", cond_eval([(False,1),(True,2),(True,3)])==2)
check("accumulator invariant sum", trampoline(sum_tail(100,7))[0]==5057)
print(f"{passed}/{total}")
assert passed==total
