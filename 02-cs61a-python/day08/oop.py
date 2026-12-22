ok=0; tot=0
def chk(c):
    global ok,tot; tot+=1; ok+=bool(c)
class Account:
    interest=0.02
    def __init__(self,holder,balance=0):
        self.holder=holder; self.balance=balance
    def deposit(self,amt):
        self.balance+=amt; return self.balance
    def withdraw(self,amt):
        if amt>self.balance: return "Insufficient funds"
        self.balance-=amt; return self.balance
class Checking(Account):
    withdraw_fee=1
    def withdraw(self,amt):
        return Account.withdraw(self,amt+self.withdraw_fee)
a=Account("Youyou",100); chk(a.deposit(50)==150); chk(a.withdraw(30)==120)
chk(a.withdraw(1000)=="Insufficient funds" and a.balance==120)
chk(Account.interest==0.02 and a.interest==0.02)
a.interest=0.05; chk(Account.interest==0.02)  # instance shadows class
c=Checking("Xiaoyou",100); chk(c.withdraw(10)==89); chk(isinstance(c,Account))
chk(type(c).__name__=="Checking"); chk(hasattr(c,"deposit"))
# method binding: Account.deposit(a,10) == a.deposit(10)
chk(Account.deposit(a,10)==130)
# dispatch via dict (message passing, CP2.5 style)
def make_counter():
    n=[0]
    def dispatch(m):
        if m=="inc": n[0]+=1; return n[0]
        if m=="get": return n[0]
    return dispatch
cnt=make_counter(); chk(cnt("inc")==1 and cnt("inc")==2 and cnt("get")==2)
print(f"{ok}/{tot} pass"); assert ok==tot
