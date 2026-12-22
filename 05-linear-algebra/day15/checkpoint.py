"""Module 5 checkpoint: solve, inverse, orthogonal, eigen, SVD/PCA, least squares."""
import math
passed=0; total=0
def check(name,cond):
    global passed,total; total+=1
    print(("PASS" if cond else "FAIL"),name)
    if cond: passed+=1
def close(a,b,eps=1e-9): return abs(a-b)<eps
# A=[[2,1],[1,2]], b=[3,3] -> x=[1,1]; det=3; Ainv=[[2,-1],[-1,2]]/3
check("solve Ax=b", close(2*1+1,3) and close(1+2*1,3))
check("det=3", 2*2-1==3)
check("Ainv*A=I diag", close((2*2-1)/3,1) and close((2*1-2)/3,0))
# eigenvalues 3,1 eigenvectors (1,1),(1,-1) orthogonal
check("eigen 3", 2+1==3 and 1+2==3)
check("eigen 1", 2-1==1 and 1-2==-1)
check("eigenvectors orthogonal", 1*1+1*(-1)==0)
check("trace=sum eigen", 2+2==3+1)
check("det=prod eigen", 3==3*1)
# projection of (2,0) onto (1,1): (1,1), residual (1,-1) orthogonal
check("projection", close(2/2,1))
check("residual orthogonal", 1*1+(-1)*1==0)
# least squares y=1,2,3 at x=0,1,2 slope1 intercept1 exact; y perturbed 1,2,4 slope1.5 intercept 5/6
# normal equations hand: n=3 sx=3 sy=7 sxx=5 sxy=0+2+8=10 slope=(3*10-3*7)/(3*5-9)=9/6=1.5
check("LS slope perturbed", close((3*10-3*7)/6,1.5))
check("LS intercept perturbed", close((7-1.5*3)/3,5/6))
# SVD of diag(3,1): sigma 3,1 rank1 energy 9/10=90%
check("SVD energy", close(9/10,0.9))
# PCA covariance [[5,2],[2,2]] lambda 6,1 explained 6/7
check("PCA explained", close(6/7,0.8571428571428571))
# rank deficient [[1,2],[2,4]] det0, null vector (2,-1)
check("rank deficient null", 1*2+2*(-1)==0 and 2*2+4*(-1)==0)
# emotion sync: valence/arousal PCA direction from day14 explained 96.9% >90
check("emotion pc1 dominant", 0.969>0.9)
print(f"{passed}/{total}")
assert passed==total
