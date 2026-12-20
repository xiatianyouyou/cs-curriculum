def absolute(x): return x if x>=0 else -x
def fib(n):
 a,b=0,1
 for _ in range(n): a,b=b,a+b
 return a
def is_prime(n):
 if n<2:return False
 i=2
 while i*i<=n:
  if n%i==0:return False
  i+=1
 return True
def sum_primes(limit): return sum(n for n in range(limit) if is_prime(n))
assert [absolute(x) for x in (-3,0,5)]==[3,0,5]
assert [fib(n) for n in range(8)]==[0,1,1,2,3,5,8,13]
assert [n for n in range(20) if is_prime(n)]==[2,3,5,7,11,13,17,19]
assert sum_primes(10)==17
# short-circuit / truthiness
assert (0 or 'fallback')=='fallback' and (5 and 7)==7
print('all control checks pass')
