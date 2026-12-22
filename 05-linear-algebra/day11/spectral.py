import math
# Symmetric A=[[2,1],[1,2]] eigenvalues 3,1 eigenvectors (1,1)/sqrt2,(1,-1)/sqrt2 orthogonal
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
A=[[2,1],[1,2]]
ck("symmetric",A[0][1]==A[1][0])
# trace=4 det=3 lambda 3,1
ck("trace",A[0][0]+A[1][1]==4); ck("det",A[0][0]*A[1][1]-A[0][1]*A[1][0]==3)
s=1/math.sqrt(2); q1=[s,s]; q2=[s,-s]
ck("q1 unit",abs(q1[0]**2+q1[1]**2-1)<1e-9); ck("orthogonal",abs(q1[0]*q2[0]+q1[1]*q2[1])<1e-9)
def mv(M,v): return [M[0][0]*v[0]+M[0][1]*v[1],M[1][0]*v[0]+M[1][1]*v[1]]
ck("Aq1=3q1",all(abs(a-3*b)<1e-9 for a,b in zip(mv(A,q1),q1)))
ck("Aq2=1q2",all(abs(a-1*b)<1e-9 for a,b in zip(mv(A,q2),q2)))
# quadratic form x^T A x for x=(1,0)=2, (1,1)=6, (1,-1)=2 ; positive definite (eig>0)
def qf(x): y=mv(A,x); return x[0]*y[0]+x[1]*y[1]
ck("qf(1,0)=2",qf([1,0])==2); ck("qf(1,1)=6",qf([1,1])==6); ck("qf(1,-1)=2",qf([1,-1])==2)
ck("posdef eig>0",3>0 and 1>0)
# Rayleigh quotient max = lambda_max along q1
ck("rayleigh q1=3",abs(qf(q1)-3)<1e-9)
# reconstruction Q Lambda Q^T = A
# Q columns q1,q2
rec=[[3*q1[0]*q1[0]+1*q2[0]*q2[0],3*q1[0]*q1[1]+1*q2[0]*q2[1]],[3*q1[1]*q1[0]+1*q2[1]*q2[0],3*q1[1]*q1[1]+1*q2[1]*q2[1]]]
ck("QLQt=A",all(abs(rec[i][j]-A[i][j])<1e-9 for i in range(2) for j in range(2)))
for n,ok in checks: print(n,ok)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} passed")
assert all(ok for _,ok in checks)
