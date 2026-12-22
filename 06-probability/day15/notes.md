# Module 6 Day 15 — Gradient boosting / 梯度提升
- Stagewise: F += lr * stump(residuals); for squared loss negative gradient = residual. / 逐轮拟合残差，平方损失负梯度即残差。
- Bagging (day14) parallel, cuts variance; boosting sequential, cuts bias. / 袋装并行降方差，提升串行降偏差。
- lr (shrinkage) trades against rounds; early stopping on validation is the regularizer. / 学习率与轮数互换，验证集早停防过拟合。
- Evidence: gradient_boosting.py 12/12 (MSE 6.1523 -> 1.6833 one round -> 0.1276 ten rounds lr=1; first split x<=4|x>=5, leaves -1.6375/+2.7292).
