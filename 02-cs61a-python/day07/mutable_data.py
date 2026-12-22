passed=total=0
def check(name,cond):
    global passed,total; total+=1; passed+=bool(cond); print(("PASS" if cond else "FAIL"),name)
# aliasing: mutation visible through all names bound to same object
a=[1,2]; b=a; b.append(3); check("alias sees append",a==[1,2,3] and a is b)
c=a[:]; c.append(4); check("slice copy independent",a==[1,2,3] and c==[1,2,3,4] and c is not a)
# nested sharing: shallow copy shares inner lists
m=[[1],[2]]; n=m[:]; n[0].append(9); check("shallow copy shares inner",m==[[1,9],[2]])
# identity vs equality
x=[1,2]; y=[1,2]; check("equal not identical",x==y and x is not y)
# dict mutation / counting
counts={}
for w in "abcaab": counts[w]=counts.get(w,0)+1
check("dict counts",counts=={'a':3,'b':2,'c':1})
check("dict get default",counts.get('z',0)==0 and 'z' not in counts)
# nonlocal: stateful withdraw (CP 2.4 bank account)
def make_withdraw(balance):
    def withdraw(amount):
        nonlocal balance
        if amount>balance: return "Insufficient funds"
        balance-=amount; return balance
    return withdraw
w1,w2=make_withdraw(100),make_withdraw(50)
check("nonlocal state persists",w1(30)==70 and w1(20)==50)
check("separate frames independent",w2(10)==40 and w1(5)==45)
check("insufficient no mutation",w1(999)=="Insufficient funds" and w1(45)==0)
# referential transparency broken by mutation
s=[1]
def f():
    s.append(1); return len(s)
check("mutation breaks transparency",f()==2 and f()==3)
# tuple immutable, but mutable inside can change
t=([1],2); t[0].append(2); check("tuple holds mutable",t==([1,2],2))
try:
    t[1]=3; check("tuple immutable",False)
except TypeError: check("tuple immutable",True)
print(f"{passed}/{total}")
