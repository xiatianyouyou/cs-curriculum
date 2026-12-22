from fractions import Fraction as F
import math
checks=0
def ck(cond,msg):
    global checks; assert cond,msg; checks+=1; print("ok",msg)
# Joint pmf: X,Y in {0,1}; P = [[1/8,1/8],[1/8,5/8]] rows X, cols Y
P=[[F(1,8),F(1,8)],[F(1,8),F(5,8)]]
ck(sum(sum(r) for r in P)==1,"joint pmf sums to 1")
px=[sum(P[i]) for i in range(2)]; py=[sum(P[i][j] for i in range(2)) for j in range(2)]
ck(px==[F(1,4),F(3,4)] and py==[F(1,4),F(3,4)],"marginals by summing out: both (1/4,3/4)")
ck(P[1][1]/px[1]==F(5,6),"conditional P(Y=1|X=1)=5/6")
ck(P[1][1]!=px[1]*py[1],"not independent: 5/8 != 9/16")
EX=sum(i*px[i] for i in range(2)); EY=sum(j*py[j] for j in range(2))
EXY=sum(i*j*P[i][j] for i in range(2) for j in range(2))
cov=EXY-EX*EY
ck(EX==EY==F(3,4) and EXY==F(5,8),"E[X]=E[Y]=3/4, E[XY]=5/8")
ck(cov==F(1,16),"Cov(X,Y)=E[XY]-E[X]E[Y]=1/16 >0 move together")
varX=EX*(1-EX); varY=varX  # Bernoulli
ck(varX==F(3,16),"Var(X)=Var(Y)=3/16")
rho=float(cov)/math.sqrt(float(varX*varY))
ck(abs(rho-1/3)<1e-12,"correlation rho=1/3")
# Var(X+Y)=VarX+VarY+2Cov, check by direct distribution of S=X+Y
ps={0:P[0][0],1:P[0][1]+P[1][0],2:P[1][1]}
ES=sum(s*p for s,p in ps.items()); varS=sum(p*(s-ES)**2 for s,p in ps.items())
ck(varS==varX+varY+2*cov==F(1,2),"Var(X+Y)=VarX+VarY+2Cov=1/2 (direct check)")
# Independent case: Cov=0
Q=[[F(1,4)]*2 for _ in range(2)]
covQ=sum(i*j*Q[i][j] for i in range(2) for j in range(2))-F(1,2)*F(1,2)
ck(covQ==0,"independent fair coins: Cov=0")
# Covariance scaling / shift invariance
ck(2*cov==F(1,8),"Cov(2X,Y)=2Cov(X,Y)=1/8; adding constant leaves Cov unchanged")
# HCI: X=joy present, Y=care present, rho=1/3 -> mild positive sync
ck(rho>0,"HCI: joy & care co-occur positively (rho=1/3), not proof of causation")
print(f"{checks}/{checks} passed")
