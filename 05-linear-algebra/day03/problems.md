# Day28 Module5 Matrix ops & inverse / 矩阵运算与逆
- AB=[[19,22],[43,50]], BA=[[23,34],[31,46]]: multiplication not commutative / 乘法不可交换
- (AB)^T = B^T A^T (order flips) / 转置顺序翻转
- det(A)=-2, A^-1=[[-2,1],[3/2,-1/2]] via Gauss-Jordan on [A|I] / 增广单位阵消元求逆
- Singular [[1,2],[2,4]]: no inverse (det=0, rows dependent) / 奇异无逆
- HCI: emotion weights recovered by inverse from 3 observations -> (2,1,-2) / 逆矩阵反解情绪权重
- Evidence: matrix_ops.py 12/12. 卡点: first HCI matrix was singular (det=0) — verification caught it.
