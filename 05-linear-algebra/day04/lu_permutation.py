from fractions import Fraction as F
checks=0
def ck(cond,msg):
    global checks; assert cond,msg; checks+=1; print("ok",msg)
def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def transpose(A): return [list(r) for r in zip(*A)]
def lu(A):
    n=len(A); L=[[F(1) if i==j else F(0) for j in range(n)] for i in range(n)]
    U=[[F(x) for x in r] for r in A]
    for k in range(n):
        assert U[k][k]!=0
        for i in range(k+1,n):
            m=U[i][k]/U[k][k]; L[i][k]=m
            for j in range(k,n): U[i][j]-=m*U[k][j]
    return L,U
def solve_lu(L,U,b):
    n=len(L); y=[F(0)]*n; x=[F(0)]*n
    for i in range(n): y[i]=F(b[i])-sum(L[i][j]*y[j] for j in range(i))
    for i in reversed(range(n)): x[i]=(y[i]-sum(U[i][j]*x[j] for j in range(i+1,n)))/U[i][i]
    return x

# Permutation: swap rows 1 and 2 of I (3x3)
P=[[0,1,0],[1,0,0],[0,0,1]]
A=[[2,1,1],[4,3,3],[8,7,9]]
PA=matmul(P,A)
ck(PA==[[4,3,3],[2,1,1],[8,7,9]],"P swaps rows 1-2")
ck(matmul(P,transpose(P))==[[1,0,0],[0,1,0],[0,0,1]],"P P^T=I so P^-1=P^T")
ck(matmul(P,P)==[[1,0,0],[0,1,0],[0,0,1]],"single swap is its own inverse")

# LU of A (no pivoting needed: pivots 2,1,2)
L,U=lu(A)
ck(matmul(L,U)==A,"A = LU exactly (Fractions)")
ck(all(L[i][i]==1 for i in range(3)) and L[0][1]==L[0][2]==L[1][2]==0,"L unit lower triangular")
ck(all(U[i][j]==0 for i in range(3) for j in range(i)),"U upper triangular")
ck([U[i][i] for i in range(3)]==[F(2),F(1),F(2)],"pivots are 2,1,2")
det=U[0][0]*U[1][1]*U[2][2]
ck(det==4,"det(A)=product of pivots=4")
# Solve Ax=b, b=A*[1,1,1]=[4,10,24]
x=solve_lu(L,U,[4,10,24])
ck(x==[F(1),F(1),F(1)],"forward+back substitution solves Ax=b -> (1,1,1)")
# Reuse same LU for another b: b=A*[1,0,-1]=[1,1,-1]
x2=solve_lu(L,U,[1,1,-1])
ck(x2==[F(1),F(0),F(-1)],"same LU reused for second b -> (1,0,-1)")
# PA = LU form: permute first, then factor PA
L2,U2=lu(PA)
ck(matmul(L2,U2)==PA,"PA = L U (row exchange recorded in P)")
# Emotion weights: solve with LU, A w = [4,10,24] same system read as feature->score
ck(solve_lu(L,U,[4,10,24])==[F(1),F(1),F(1)],"HCI: LU solves emotion feature weights (1,1,1) once, reuse per message")
print(f"{checks}/{checks} passed")
