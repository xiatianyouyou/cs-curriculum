# 06-probability — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念

## What I built / 我做了什么

## Where I got stuck / 卡点与解决

## Checkpoint self-check / 过关自测

## Day 1 (2026-12-22) Stats basics / 统计基础
- Mean/median center, variance spread; sample var divides by n-1 (Bessel). 均值中位数看中心，方差看散布；样本方差除以 n-1。
- Bayes: posterior is dragged down by a tiny prior (base rate). 贝叶斯后验被极小先验拉低，基率决定成败。
- Binomial pmf sums to 1, E=np; die E=7/2 Var=35/12. 二项分布概率和为1、期望np；骰子期望7/2方差35/12。
- Evidence: day01/stats_basics.py 18/18. Problems: day01/problems.md.

## Day28 分布 Distributions
几何等成功、泊松数事件、均匀看长度、指数无记忆、正态68-95。Geometric waits for first success, Poisson counts events, uniform measures length, exponential is memoryless, normal follows 68-95. 14/14.

## Day29 联合分布与协方差 Joint distributions & covariance
边际是把另一变量加掉，条件是联合除边际；Cov=E[XY]-E[X]E[Y]，rho标准化到[-1,1]，Var(X+Y)多2Cov项。Marginals sum out the other variable, conditionals divide joint by marginal; Cov=E[XY]-E[X]E[Y], correlation normalizes it, Var(X+Y) gains a 2Cov term. 12/12.

## Day30 条件期望与贝叶斯 Conditional expectation & Bayes
E[X|Y]按组算平均，全期望加权还原E[X]；贝叶斯后验=似然×先验/证据，先验极小时后验仍低（筛查2/13），赔率形式乘似然比。Conditional means average within groups and total expectation rebuilds E[X]; Bayes posterior is likelihood times prior over evidence, tiny priors stay low (screening 2/13), odds form multiplies by the likelihood ratio. 12/12.

## Day31 估计量与置信区间 Estimators & confidence intervals
样本均值无偏、样本方差除 n-1 才无偏；SE=s/√n，95%CI≈均值±1.96SE，n 变4倍区间宽减半，置信越高区间越宽。The sample mean is unbiased and sample variance needs n-1; SE=s/√n, a 95% CI is mean±1.96SE, quadrupling n halves the width. 12/12.

## Day06 假设检验 (2026-12-22)
z=(估计-H0)/SE，|z|>1.96在5%拒绝；不拒绝≠证明H0。EN: Reject when |z|>1.96 at 5%; failing to reject does not prove H0.

## Day33 回归入门 Regression
斜率 a=Sxy/Sxx=r·sy/sx，直线过 (x̄,ȳ)；R²=1−SSE/SST 是直线解释的波动份额，简单回归里等于 r²；r 只量线性、相关不等于因果。Slope is Sxy/Sxx, the line passes through the means, R^2 is the explained share of variance and equals r^2 in simple regression; r sees only linear association, and correlation is not causation. 12/12.

## Day34 多元回归/残差诊断 Multiple regression & residuals
正规方程 (XᵀX)β=Xᵀy 精确解 β=(13/12,9/4,−4/3)，R²=55/56；残差和为零且与每列正交；加对变量降 SSE，离群点残差占 SSE 大头先查。Normal equations give beta exactly, R^2=55/56; residuals sum to zero and are orthogonal to each column; outliers dominate SSE and get checked first. 12/12.

## Day35 逻辑回归入门 Logistic regression
sigmoid 把 log-odds 压回 (0,1) 概率，系数 e^b 是赔率比；对数损失罚自信的错误；梯度下降拟合平静→快乐 b0≈-1.875、b1≈0.567、准确率0.80、边界 x*≈3.31；完全可分需正则化。The sigmoid maps log-odds back to a probability, exp(beta) is the odds ratio, log loss punishes confident errors, and gradient descent fits calm-to-happy with 0.80 accuracy; separable data needs regularization. 12/12.

## Day36 (2026-12-23 01:23) CV
- Module6 day10 cross-validation 12/12, LOO linear 1.1596 vs train 0.5143.

## Day37 正则化入门 Regularization
Ridge 斜率=Sxy/(Sxx+λ) 平滑收缩、永不为0；lasso 软阈值 λ≥27 时斜率精确为0、能选变量；截距不罚先中心化。训练误差永远偏爱 λ=0，选 λ 靠交叉验证；本数据 LOO 以 λ=0 的1.1596最好，信号强时正则化帮倒忙。Ridge shrinks smoothly and never to zero, lasso soft-thresholds to exact zero; the intercept stays unpenalized, training error always prefers lambda=0 so CV must choose it, and here CV picks no regularization. 12/12.

## Day12 偏差-方差/学习曲线入门 / Bias-variance intro
- 期望测试 MSE=偏差²+方差+不可约噪声。Expected test MSE = bias^2 + variance + irreducible noise.
- 模拟 f=x²、x0=0.9：线性偏差²≈0.242、方差≈0.045；二次偏差≈0；五次方差>10倍线性。Too simple underfits, too flexible wobbles.
- 学习曲线（同一组6点）：训练 MSE 2.25→0.5143→~0，LOO 3.24→1.1596→37.24，线性最好。Train error always falls; validation picks the sweet spot. 加数据降方差不降偏差。

## Day13 决策树入门 / Decision trees intro
- 贪心选加权基尼最小的分裂；基尼纯=0、50/50=0.5，熵50/50=1 bit。Greedy splits minimize weighted Gini impurity.
- 情绪词数据最佳分裂强度≤3.5 完美分开，信息增益1 bit。XOR shows greedy blindness: stump 2/4, forced depth-2 4/4.
- 深树背噪声，min_samples/深度是偏差-方差旋钮。Deep trees memorize noise; depth and min_samples trade bias against variance. 12/12.

## Day14 随机森林/集成入门 / Random forest & bagging
- 平均 B 个独立估计方差 σ²/B；相关 ρ 时下限 ρσ²+(1-ρ)σ²/B，去相关（特征随机）才有增益。Averaging cuts variance; correlation sets the floor, feature randomness decorrelates trees.
- Bootstrap 袋外概率 (1-1/n)^n→1/e≈36.8% 可作验证；5个60%弱分类器多数投票升到68.256%。OOB ~36.8%; majority vote lifts 60% to 68.256%. 12/12.

## Day24 微调/迁移/LoRA Fine-tuning, transfer, LoRA
迁移阶梯：few-shot 0 参数、探针 1538、LoRA r=8 占 0.272%、adapter 约2.2%、全量100%；80样本探针0.945对原始线性0.571，预训练送的是表示；全量微调灾难性遗忘，小学习率/冻结/LoRA 防。Transfer ladder from 0-param prompting to full FT; LoRA r=8 is 0.272%; probe 0.945 vs raw 0.571 shows representation is the gift; forgetting is fought with freezing, low LR, LoRA. 13/13.
