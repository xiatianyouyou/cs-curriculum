# Day 26 Checkpoint Problems / 检查点习题
1. Test 99% sensitive, 5% FPR, prevalence 0.1%: P(D|+)? 阳性后患病概率？
   ≈1.94% — most positives are false. 多数阳性是假阳性。
2. E[#empty bins] throwing n balls into n bins? n球入n箱空箱期望？
   n(1-1/n)^n → n/e by indicator linearity. 指示变量线性。
3. How much more data to halve a CI? 置信区间减半要多少数据？
   4x, width ∝ 1/sqrt(n). 四倍数据。
4. Why is MLE sigma biased down? MLE方差为何偏小？
   Deviations measured from fitted mean, not true mean; E[sum]= (n-1)sigma^2. 用拟合均值量偏差，期望少一份。
