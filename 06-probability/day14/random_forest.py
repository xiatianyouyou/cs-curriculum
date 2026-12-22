"""Random forest / bagging: variance of average, bootstrap OOB, majority vote."""
import math, random
passed=0; total=0
def check(name,cond):
    global passed,total; total+=1
    print(("PASS" if cond else "FAIL"),name)
    if cond: passed+=1
def close(a,b,eps=1e-9): return abs(a-b)<eps
# Var(mean of B iid, var s2)=s2/B ; correlated rho: rho*s2+(1-rho)*s2/B
s2=4.0
check("bagging B=1 var", close(s2/1,4))
check("bagging B=4 iid var", close(s2/4,1))
check("bagging B=100 iid var", close(s2/100,0.04))
rho=0.5; B=100
check("correlated floor", close(rho*s2+(1-rho)*s2/B,2.02))
check("rho=1 no gain", close(1*s2+0,4))
check("rho=0 full gain", close(0+(1)*s2/B,0.04))
# bootstrap OOB prob (1-1/n)^n -> 1/e ~0.368
check("OOB n=10", close((1-1/10)**10,0.3486784401,1e-9))
check("OOB limit approx", abs((1-1/1000)**1000-1/math.e)<0.001)
# majority vote: 5 trees votes 1,1,0,1,0 ->1 ; tie handling even
check("majority vote", sum([1,1,0,1,0])>2.5)
# simulation: averaging noisy estimators reduces MSE vs single (seeded)
random.seed(7)
single=[]; avg=[]
for _ in range(2000):
    xs=[random.gauss(0,2) for _ in range(25)]
    single.append(xs[0]**2); avg.append((sum(xs)/25)**2)
check("sim avg MSE < single/5", sum(avg)/len(avg) < sum(single)/len(single)/5)
# feature randomness decorrelates: lower rho -> lower var (monotone)
check("decorrelation helps", (0.2*s2+0.8*s2/50) < (0.8*s2+0.2*s2/50))
# emotion sync: 5 weak emotion classifiers each 60% indep, majority accuracy sum_{k>=3} C5k .6^k .4^(5-k)
acc=sum(math.comb(5,k)*0.6**k*0.4**(5-k) for k in range(3,6))
check("majority 60%->68.256%", close(acc,0.68256,1e-9))
print(f"{passed}/{total} acc={acc}")
assert passed==total
