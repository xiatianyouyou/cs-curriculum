checks=[]
def ck(n,c): checks.append((n,bool(c)))
# Stream: lazy cons with thunk rest (CP 4.2)
class Stream:
    def __init__(self,first,rest=lambda:Stream.empty):
        self.first=first; self._rest=rest; self._computed=False; self._rest_val=None
    @property
    def rest(self):
        if not self._computed:
            self._rest_val=self._rest(); self._computed=True
        return self._rest_val
Stream.empty=None
def integers_from(n): return Stream(n,lambda:integers_from(n+1))
def take(s,k):
    out=[]
    while k and s is not None: out.append(s.first); s=s.rest; k-=1
    return out
ck("naturals", take(integers_from(1),5)==[1,2,3,4,5])
def map_stream(f,s): return Stream(f(s.first),lambda:map_stream(f,s.rest)) if s else None
ck("map squares", take(map_stream(lambda x:x*x,integers_from(1)),4)==[1,4,9,16])
def filter_stream(p,s):
    while s and not p(s.first): s=s.rest
    return Stream(s.first,lambda:filter_stream(p,s.rest)) if s else None
ck("filter even", take(filter_stream(lambda x:x%2==0,integers_from(1)),4)==[2,4,6,8])
# sieve primes (lazy, infinite)
def sieve(s): return Stream(s.first,lambda:sieve(filter_stream(lambda x:x%s.first!=0,s.rest)))
ck("primes", take(sieve(integers_from(2)),6)==[2,3,5,7,11,13])
# memoization of rest: thunk called once
calls=[0]
def counted(): calls[0]+=1; return integers_from(99)
s=Stream(1,counted); _=s.rest; _=s.rest
ck("rest memoized", calls[0]==1)
# Declarative (CP 4.3): state what, not how — SQL-like select over table
photos=[{"no":80,"status":"checked"},{"no":81,"status":"redo"},{"no":82,"status":"checked"}]
checked=[p["no"] for p in photos if p["status"]=="checked"]
ck("declarative select", checked==[80,82])
ck("declarative count", sum(1 for p in photos if p["status"]=="checked")==2)
# emotion stream for HCI: lazy score stream from lexicon, take prefix
lex={"love":1,"great":1,"bad":-1,"hate":-1}
words=["love","bad","great","great","hate"]
def score_stream(ws):
    if not ws: return None
    return Stream(lex.get(ws[0],0),lambda:score_stream(ws[1:]))
ck("emotion stream", take(score_stream(words),5)==[1,-1,1,1,-1])
ck("emotion prefix sum", sum(take(score_stream(words),3))==1)
for n,c in checks: print(n,"OK" if c else "FAIL")
print(f"{sum(c for _,c in checks)}/{len(checks)} passed")
assert all(c for _,c in checks)
