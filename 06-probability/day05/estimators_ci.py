import math
from fractions import Fraction as F
checks=[]
# sample mean unbiased for mu; sample var (n-1) unbiased, /n biased down
data=[2,4,4,6,9]; n=len(data); mean=sum(data)/n
checks.append(mean==5)
ss=int(sum((x-mean)**2 for x in data))
checks.append(ss==28)
checks.append(F(ss,n-1)==7)          # s^2
checks.append(F(ss,n)==F(28,5))      # biased MLE var smaller
# SE = s/sqrt(n)
se=math.sqrt(7/5)
checks.append(abs(se-1.1832)<1e-3)
# 95% CI approx mean +-1.96 SE
lo,hi=mean-1.96*se,mean+1.96*se
checks.append(abs(lo-2.6808)<1e-3 and abs(hi-7.3192)<1e-3)
# quadrupling n halves SE (width shrinks sqrt)
checks.append(abs((math.sqrt(7/20))/(se)-0.5)<1e-9)
# proportion estimator p_hat, SE sqrt(p(1-p)/n): 40/100
p=0.4; sep=math.sqrt(p*0.6/100)
checks.append(abs(sep-0.049)<1e-3)
checks.append(abs((p-1.96*sep)-0.304)<1e-3)
# emotion scores mean estimate: [5,5,5,5] mean5 var0 CI collapses
checks.append(sum([5]*4)/4==5)
# consistency: LLN sample mean -> mu; bias of mean 0, var sigma^2/n decreasing
checks.append(9/100 < 9/25)
# margin of error grows with confidence: 2.576>1.96
checks.append(2.576*se>1.96*se)
print(f"{sum(checks)}/{len(checks)}")
assert all(checks)
