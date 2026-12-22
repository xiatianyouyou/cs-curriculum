# CP 2.6 Implementing Classes and Objects: build OOP from dicts/functions
checks=[]
def ck(name,got,want):
    ok=got==want; checks.append(ok); print(name,got,want,ok)

# class as dict of attributes + __init__-like constructor, instance as dict
def make_class(attrs, base=None):
    def get(name):
        if name in attrs: return attrs[name]
        if base: return base('get')(name)
        raise AttributeError(name)
    def set_(name, value): attrs[name]=value
    def new(*args):
        inst={'__class__':cls}
        init=get('__init__'); init(inst,*args); return inst
    def cls(msg):
        return {'get':get,'set':set_,'new':new}[msg]
    return cls

def bind_method(inst, name):
    fn=inst['__class__']('get')(name)
    return lambda *a: fn(inst,*a)

Account=make_class({
    'interest':0.02,
    '__init__':lambda self,holder: self.update(holder=holder,balance=0),
    'deposit':lambda self,amt: self.update(balance=self['balance']+amt) or self['balance'],
    'withdraw':lambda self,amt: self.update(balance=self['balance']-amt) or self['balance'],
})
a=Account('new')('youyou'); ck("init balance",a['balance'],0)
ck("deposit",bind_method(a,'deposit')(100),100)
ck("withdraw",bind_method(a,'withdraw')(30),70)
ck("class attr via class",Account('get')('interest'),0.02)
# inheritance: Checking overrides withdraw with fee, reuses deposit/__init__
Checking=make_class({
    'withdraw_fee':1,
    'withdraw':lambda self,amt: (self.update(balance=self['balance']-amt-1) or self['balance']),
}, base=Account)
c=Checking('new')('xiaoyou'); bind_method(c,'deposit')(100)
ck("checking fee withdraw",bind_method(c,'withdraw')(30),69)
ck("inherited interest",Checking('get')('interest'),0.02)
# instances independent; class attr change seen by all (shared), instance shadow wins
b=Account('new')('taotao'); ck("independent",b['balance'],0)
Account('set')('interest',0.03); ck("shared class attr",Account('get')('interest'),0.03)
a['interest']=0.05; ck("instance shadow",a['interest'],0.05)
ck("other not shadowed",Account('get')('interest'),0.03)
# generic function dispatch by type tag (preview 2.7)
def area(shape):
    return {'circle':lambda s:3.14159*s[1]**2,'square':lambda s:s[1]**2}[shape[0]](shape)
ck("generic square",area(('square',3)),9)
print(f"{sum(checks)}/{len(checks)} pass"); assert all(checks)
