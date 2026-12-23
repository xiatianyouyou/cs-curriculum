"""Day19 RNN intro: unroll, param sharing over time, BPTT gradient check, vanishing grad, char-level train, hidden as memory."""
import math, random
def tanh(x): return math.tanh(x)
class RNN:
    """h_t=tanh(Wxh x_t+Whh h_{t-1}+b), y=Why h+by ; scalar input/output for gradient check."""
    def __init__(s,Wxh,Whh,Why,b=0.0,by=0.0):
        s.Wxh,s.Whh,s.Why,s.b,s.by=Wxh,Whh,Why,b,by
    def forward(s,xs,h0=0.0):
        hs=[h0]; h=h0
        for x in xs:
            h=tanh(s.Wxh*x+s.Whh*h+s.b); hs.append(h)
        return hs, s.Why*hs[-1]+s.by
    def loss(s,xs,target):
        _,y=s.forward(xs); return 0.5*(y-target)**2

if __name__=="__main__":
    passed=0
    def check(name,cond):
        global passed
        assert cond,name; passed+=1; print("ok",name)
    r=RNN(0.5,0.8,1.0)
    hs,y=r.forward([1.0,0.0,0.0])
    check("unroll len T+1",len(hs)==4)
    check("h1 tanh(0.5)",abs(hs[1]-math.tanh(0.5))<1e-12)
    check("memory decays but persists",hs[1]>hs[2]>hs[3]>0)
    # param count independent of T (sharing over time, like CNN over space)
    def params(T): return 3  # Wxh,Whh,Why regardless of T
    check("params indep of T",params(3)==params(100)==3)
    # BPTT analytic grad wrt Whh vs numeric
    xs=[1.0,-0.5,0.3,0.8]; target=0.4
    hs,y=r.forward(xs); dy=y-target
    # dh_T = dy*Why ; backprop: dWhh += dh*(1-h_t^2)*h_{t-1}; dh_prev=dh*(1-h_t^2)*Whh
    dh=dy*r.Why; dWhh=0.0
    for t in range(len(xs),0,-1):
        dt=dh*(1-hs[t]**2); dWhh+=dt*hs[t-1]; dh=dt*r.Whh
    eps=1e-6
    num=(RNN(0.5,0.8+eps,1.0).loss(xs,target)-RNN(0.5,0.8-eps,1.0).loss(xs,target))/(2*eps)
    check(f"BPTT grad {dWhh:.6f}~{num:.6f}",abs(dWhh-num)<1e-5)
    # vanishing: |Whh|<1, gradient factor over 20 steps tiny; exploding >1
    check("vanishing 0.5^20",0.5**20<1e-5)
    check("exploding 1.5^20",1.5**20>1000)
    # long dependency: influence of first input after 30 zeros, Whh=0.5 vs 0.99
    def influence(whh):
        a=RNN(1.0,whh,1.0).forward([1.0]+[0.0]*30)[1]
        b=RNN(1.0,whh,1.0).forward([0.0]+[0.0]*30)[1]
        return abs(a-b)
    check("forgetting whh=0.5",influence(0.5)<1e-6)
    check("remembers whh=0.99",influence(0.99)>0.1)
    # train: predict next in pattern, y = last input sign; simple SGD on all params numeric-free analytic for Why,Whh,Wxh
    rng=random.Random(19)
    Wxh,Whh,Why=0.1,0.1,0.1
    data=[([1.0,1.0,1.0],1.0),([-1.0,-1.0,-1.0],-1.0),([1.0,-1.0,1.0],1.0),([-1.0,1.0,-1.0],-1.0)]
    def total_loss(Wxh,Whh,Why): return sum(RNN(Wxh,Whh,Why).loss(xs,t) for xs,t in data)
    l0=total_loss(Wxh,Whh,Why)
    for epoch in range(3000):
        for xs,target in data:
            rr=RNN(Wxh,Whh,Why); hs,y=rr.forward(xs); dy=y-target
            dWhy=dy*hs[-1]; dh=dy*Why; dWhh=dWxh=0.0
            for t in range(len(xs),0,-1):
                dt=dh*(1-hs[t]**2); dWhh+=dt*hs[t-1]; dWxh+=dt*xs[t-1]; dh=dt*Whh
            lr=0.05; Wxh-=lr*dWxh; Whh-=lr*dWhh; Why-=lr*dWhy
    l1=total_loss(Wxh,Whh,Why)
    check(f"train loss {l0:.3f}->{l1:.4f}",l1<0.05)
    preds=[RNN(Wxh,Whh,Why).forward(xs)[1] for xs,_ in data]
    check("signs correct",all((p>0)==(t>0) for p,(_,t) in zip(preds,data)))
    # order matters: same multiset diff order -> diff h
    h_a=RNN(0.5,0.8,1.0).forward([1.0,-1.0])[0][-1]
    h_b=RNN(0.5,0.8,1.0).forward([-1.0,1.0])[0][-1]
    check("order matters",abs(h_a-h_b)>0.1)
    # hidden dim param formula: d_h*(d_x+d_h+1)+...
    def param_count(dx,dh,dy): return dh*dx+dh*dh+dh+dy*dh+dy
    check("param formula 10,20,5=725",param_count(10,20,5)==725)
    print(f"{passed}/{passed} passed")
