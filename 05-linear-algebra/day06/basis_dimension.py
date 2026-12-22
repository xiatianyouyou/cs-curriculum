from fractions import Fraction as F
def rank(mat):
    m=[row[:] for row in mat]; r=0
    for c in range(len(m[0])):
        piv=next((i for i in range(r,len(m)) if m[i][c]!=0),None)
        if piv is None: continue
        m[r],m[piv]=m[piv],m[r]
        m[r]=[x/m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i!=r and m[i][c]!=0:
                f=m[i][c]; m[i]=[a-f*b for a,b in zip(m[i],m[r])]
        r+=1
    return r
def indep(vecs): # columns
    mat=[[F(vecs[j][i]) for j in range(len(vecs))] for i in range(len(vecs[0]))]
    return rank(mat)==len(vecs)
checks=[]
checks.append(indep([(1,0),(0,1)]))                       # standard basis R2
checks.append(not indep([(1,2),(2,4)]))                   # dependent
checks.append(not indep([(1,0),(0,1),(1,1)]))             # 3 vecs in R2 dependent
checks.append(indep([(1,0,0),(0,1,0),(0,0,1)]))          # R3 basis dim3
checks.append(rank([[F(1),F(2),F(3)],[F(2),F(4),F(6)]])==1)
checks.append(rank([[F(1),F(0),F(2)],[F(0),F(1),F(3)]])==2)  # dim column space
# basis coordinates: (5,7)=5e1+7e2 ; in basis (1,1),(1,-1): a+b=5,a-b=7 -> a=6,b=-1
checks.append((6+ -1,6- -1)==(5,7))
# nullity = n-rank: 2x3 rank2 -> nullity1
checks.append(3-2==1)
# emotion basis: joy=(1,0) calm=(0,1); mixed (3,2)=3joy+2calm, unique coords
checks.append(indep([(1,0),(0,1)]) and (3,2)==(3*1+2*0,3*0+2*1))
# adding dependent emotion vec (2,2)=2*(1,1) does not raise dim
checks.append(rank([[F(1),F(2)],[F(1),F(2)]])==1)
# span dim = rank; 4 vecs rank3 in R3 -> basis subset size3
checks.append(rank([[F(1),F(0),F(0),F(1)],[F(0),F(1),F(0),F(1)],[F(0),F(0),F(1),F(1)]])==3)
# dependent iff some nontrivial combo zero: 2*(1,2)-1*(2,4)=0
checks.append((2*1-2,2*2-4)==(0,0))
print(f"{sum(checks)}/{len(checks)}")
assert all(checks)
