# Day 7 Problems — Random variables / 随机变量入门

1. Die PMF uniform 1/6; CDF(3)=1/2. E=7/2, Var=E[X^2]-E[X]^2=91/6-49/4=35/12.
2. Bernoulli(p): E=p, Var=p(1-p) — variance peaks at p=1/2.
3. Binomial(10,1/2): E=np=5, Var=np(1-p)=5/2, P(X=5)=C(10,5)/1024=63/256, P(X>=1)=1023/1024.
4. Geometric(p=1/6) trials to first success: E=1/p=6; P(X>6)=(5/6)^6 (memoryless tail).
5. Indicator linearity: E[fixed points in random perm of 5]=5*(1/5)=1, no independence needed.
   E[distinct values in 2 rolls]=6*(1-(5/6)^2)=11/6.
6. Convolution two dice: P(S=7)=6/36=1/6, E=7 (linearity), Var=35/6 (independence => variances add),
   CDF(6)=15/36=5/12.
7. Markov P(X>=6)=1/6 <= E/6=7/12 (loose); Chebyshev P(|X-mu|>=2)=1/3 <= Var/4=35/48.
   Bounds need almost no assumptions, so they are weak but universal.
8. Poisson(2): P(0)=e^-2, E=Var=2 — rare-event limit of binomial.
All verified exactly with Fraction in random_vars.py, 17/17.
