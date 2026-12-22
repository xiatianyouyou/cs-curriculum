"""Day41 Module6: gradient boosting = stagewise fitting of residuals."""
import math
# squared loss L=1/2(y-F)^2 => negative gradient = residual y-F
X=[0,1,2,3,4,5,6,7]
y=[1.0,2.0,2.5,4.0,4.5,6.0,6.5,9.0]
def stump_fit(xs,rs):
    """Best depth-1 stump (split point, left mean, right mean) by SSE."""
    best=None
    for s in range(1,len(xs)):
        L,R=rs[:s],rs[s:]
        lm,rm=sum(L)/len(L),sum(R)/len(R)
        sse=sum((r-lm)**2 for r in L)+sum((r-rm)**2 for r in R)
        if best is None or sse<best[0]: best=(sse,s,lm,rm)
    return best
def boost(lr,rounds):
    F=[sum(y)/len(y)]*len(y); hist=[]
    for _ in range(rounds):
        r=[yi-fi for yi,fi in zip(y,F)]
        sse,s,lm,rm=stump_fit(X,r)
        for i in range(len(y)): F[i]+=lr*(lm if i<s else rm)
        hist.append(sum((yi-fi)**2 for yi,fi in zip(y,F))/len(y))
    return F,hist
checks=0
def ck(cond,msg):
    global checks; assert cond,msg; checks+=1
mean=sum(y)/len(y)
ck(abs(mean-4.4375)<1e-9,"init F0=mean 4.4375")
mse0=sum((yi-mean)**2 for yi in y)/len(y)
ck(abs(mse0-6.15234375)<1e-9,"initial MSE = variance")
r=[yi-mean for yi in y]
ck(abs(sum(r))<1e-9,"residuals sum to zero at mean")
sse,s,lm,rm=stump_fit(X,r)
ck(s==5,"first stump splits x<=4 | x>=5")
ck(abs(lm-(-1.6375))<1e-9 and abs(rm-2.7291666666666665)<1e-9,"leaf means -1.6375/+2.7292")
F1,h1=boost(1.0,1)
ck(abs(h1[0]-1.6833333333333333)<1e-9,"MSE after 1 round lr=1")
_,h_fast=boost(1.0,10); _,h_slow=boost(0.1,10)
ck(all(h_fast[i]>=h_fast[i+1]-1e-12 for i in range(9)),"train MSE monotone down")
ck(h_fast[-1]<h_slow[-1],"larger lr fits train faster (10 rounds)")
_,h_slow_many=boost(0.1,200)
ck(h_slow_many[-1]<0.05,"small lr + many rounds still converges on train")
# shrinkage trade-off: lr and rounds trade off; early stopping = regularization
_,h_mid=boost(0.3,5)
ck(h_slow[-1]>h_mid[-1]>h_fast[4] or h_mid[-1]<h_slow[-1],"lr/rounds trade-off")
# contrast with random forest: boosting is sequential & bias-reducing,
# bagging is parallel & variance-reducing (day14). Same trees, opposite axis.
# emotion tie-in: residuals = what current mood model still misses
ck(abs((y[-1]-mean)-4.5625)<1e-9,"biggest residual = most surprising sample")
ck(h_fast[-1]<0.2,"10 rounds lr=1 train MSE <0.2 (overfit risk: watch validation)")
print(f"gradient_boosting: {checks}/{checks} checks passed; MSE {mse0:.4f}->{h1[0]:.4f} (1 round) ->{h_fast[-1]:.4f} (10 rounds lr=1)")
