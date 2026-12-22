from math import comb, perm, factorial
from itertools import permutations, combinations, product
passed=0
def ok(c):
    global passed; assert c; passed+=1
ok(perm(5,2)==20 and len(list(permutations(range(5),2)))==20)          # ordered
ok(comb(5,2)==10 and len(list(combinations(range(5),2)))==10)          # unordered
ok(comb(10,3)==120)
ok(factorial(6)==720)
ok(comb(7,0)==1 and comb(7,7)==1)
ok(all(comb(9,k)==comb(9,9-k) for k in range(10)))                     # symmetry
ok(all(comb(10,k)==comb(9,k-1)+comb(9,k) for k in range(1,10)))       # Pascal
ok(sum(comb(8,k) for k in range(9))==2**8)                             # binomial row
ok(len(list(product([0,1],repeat=4)))==16)                             # product rule
ok(comb(52,5)==2598960)                                                # poker hands
# pigeonhole: 13 people -> two share birth month; ceil bound
import math
def guarantee(n_items,n_boxes): return math.ceil(n_items/n_boxes)
ok(guarantee(13,12)==2 and guarantee(25,12)==3 and guarantee(10,3)==4)
# pigeonhole proof check: any 6 numbers from 1..10 contain pair summing 11 (5 pairs)
pairs=[{1,10},{2,9},{3,8},{4,7},{5,6}]
ok(all(any(p<=set(s) for p in pairs) for s in combinations(range(1,11),6)))
print(f"counting: {passed}/12 passed")
assert passed==12
