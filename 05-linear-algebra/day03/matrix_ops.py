from fractions import Fraction as F
def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def transpose(A): return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]
def inverse(A):
    n=len(A); M=[[F(A[i][j]) for j in range(n)]+[F(1) if i==j else F(0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return None
        M[c],M[p]=M[p],M[c]; d=M[c][c]; M[c]=[x/d for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [row[n:] for row in M]
def det2(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
A=[[1,2],[3,4]]; B=[[5,6],[7,8]]
ck("AB",matmul(A,B)==[[19,22],[43,50]])
ck("BA!=AB",matmul(B,A)==[[23,34],[31,46]] and matmul(B,A)!=matmul(A,B))
ck("transpose",transpose([[1,2,3],[4,5,6]])==[[1,4],[2,5],[3,6]])
ck("(AB)^T=B^T A^T",transpose(matmul(A,B))==matmul(transpose(B),transpose(A)))
ck("det",det2(A)==-2)
inv=inverse(A); ck("A^-1",inv==[[F(-2),F(1)],[F(3,2),F(-1,2)]])
ck("A A^-1=I",matmul(A,inv)==[[1,0],[0,1]])
ck("singular no inverse",inverse([[1,2],[2,4]]) is None)
C=[[2,0,1],[1,3,2],[0,1,1]]; invC=inverse(C)
ck("3x3 inverse roundtrip",matmul(C,invC)==[[1,0,0],[0,1,0],[0,0,1]])
# HCI sync: emotion score = w1*语气+w2*用词+w3*表情, invert to recover weights for new observations
W=[[1,1,1],[2,1,0],[1,0,2]]; obs=[1,5,-2]  # true weights (2,1,-2)
invW=inverse(W); rec=[sum(invW[i][j]*obs[j] for j in range(3)) for i in range(3)]
ck("HCI recover weights via inverse",rec==[2,1,-2])
ck("identity neutral",matmul(A,[[1,0],[0,1]])==A)
ck("associative",matmul(matmul(A,B),A)==matmul(A,matmul(B,A)))
for n,ok in checks: print(("PASS" if ok else "FAIL"),n)
print(f"{sum(ok for _,ok in checks)}/{len(checks)}")
assert all(ok for _,ok in checks)
