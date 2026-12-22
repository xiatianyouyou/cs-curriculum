# 05-linear-algebra — 双语笔记 / Bilingual Notes

## Key concepts / 核心概念

## What I built / 我做了什么

## Where I got stuck / 卡点与解决

## Checkpoint self-check / 过关自测

## Day 1 (2026-12-22) Vectors / 向量
- Add/scale/dot/norm; dot=0 iff orthogonal; projection coeff (u.v)/(v.v), residual orthogonal. 加减数乘点积范数；点积零即垂直；投影系数与残差垂直。
- Matrix-vector = combination of columns. 矩阵乘向量就是列的线性组合。Emotion counts dot weights = score. 情绪计数点乘权重得分数。
- Evidence: day01/vectors.py 14/14. Problems: day01/problems.md.

## Day 2 (2026-12-22) Elimination / 消元
- Row ops preserve solutions; eliminate to upper triangular, back-substitute. 行变换不改变解集；消成上三角再回代。
- Zero pivot -> swap rows; no pivot in a column -> singular. 主元为零换行；某列无主元即奇异。
- Recovered emotion weights (2,1,-2) from three scored samples. 由三组情绪打分反解权重。
- Evidence: day02/elimination.py 14/14. Problems: day02/problems.md.

## Day28 矩阵运算与逆 Matrix ops & inverse
乘法行乘列、不可交换、结合律成立；转置翻顺序；逆用[A|I]消元，奇异无逆。Matrix multiplication is row-by-column, non-commutative but associative; transpose flips order; inverse via Gauss-Jordan on [A|I], singular matrices have none. 12/12.

## Day29 置换与LU Permutations & LU
置换矩阵换行、P^-1=P^T；消元乘数进L、主元进U，A=LU（需换行写PA=LU），det=主元乘积，分解一次前代回代多次解。Permutation matrices swap rows with P^-1=P^T; multipliers form L, pivots form U, A=LU (PA=LU with exchanges), det is the pivot product, factor once and solve many times. 12/12.

## Day30 向量空间入门 Vector spaces
子空间须含零向量且加法数乘封闭（过原点的线/面是，平移的不是）；span是全部线性组合；列空间=Ax能到达的b，零空间=Ax=0的解，维数=n-rank。A subspace contains zero and is closed under addition/scaling; span is all combinations; column space is reachable b, nullspace is Ax=0 with dimension n-rank. 12/12.

## Day31 线性无关、基与维数 Independence, basis & dimension
线性无关=只有零组合得零向量；基=无关且张成，坐标唯一；维数=基向量个数=rank，零空间维数=n-rank，多余相关向量不增加维数。Independence means only the trivial combination gives zero; a basis is independent and spanning with unique coordinates; dimension equals rank, nullity is n-rank. 12/12.

## Day07 四子空间/正交 (2026-12-22)
行空间⊥零空间、列空间⊥左零空间，维数互补到n/m。投影=沿方向分量，残差正交。EN: Row space is orthogonal to nullspace; projection leaves an orthogonal residual.

## Day33 最小二乘入门 Least squares
Ax=b 无解时取使 ||b−Ax||² 最小的 x̂，正规方程 A^T A x̂=A^T b，等价于残差与 A 每列正交，即 b 在列空间上的投影。When Ax=b has no solution, least squares minimizes ||b-Ax||^2 via the normal equations; the residual is orthogonal to every column, so Ax_hat is the projection of b onto the column space. 12/12.

## Day34 行列式入门 Determinants
det 是带符号的面积/体积缩放：2×2 为 ad−bc，三角阵为对角乘积，奇异=0；换行变号、行加倍数不变、行乘 k 则 det 乘 k；det(AB)=detA·detB，逆=1/det·伴随。The determinant is signed area/volume scaling: ad-bc for 2x2, diagonal product for triangular, zero iff singular; row swaps flip sign, det(AB)=detA detB. 12/12.

## Day35 特征值入门 Eigenvalues
Av=λv 的方向只缩放不转向；trace=λ之和、det=λ之积，特征多项式求 λ；对角化 A=SΛS⁻¹ 使 A^k 只乘 λ^k；对称阵特征向量正交，λ=0即奇异；Markov 必有 λ=1 与稳态；协方差主特征向量即 PCA 第一主成分（平静快乐同涨方向占75%）。Eigenvectors only scale under A; trace and determinant are the sum and product of eigenvalues; diagonalization makes powers trivial; symmetric eigenvectors are orthogonal; Markov chains have eigenvalue 1 and a steady state; the top covariance eigenvector is PC1. 12/12.

## Day36 (2026-12-23 01:23) Spectral / CV
- Module5 day11 symmetric spectral 13/13; Module6 day10 cross-validation 12/12. See day11/day10.

## Day37 正定矩阵/Cholesky Positive definite & Cholesky
对称 A 正定 ⟺ xᵀAx>0(x≠0) ⟺ 特征值全>0 ⟺ 顺序主子式全>0 ⟺ 主元全>0 ⟺ A=LLᵀ（Cholesky）。A=[[4,2],[2,3]] 特征值≈5.562,1.438、主元4,2、L=[[2,0],[1,√2]]；能量 xᵀAx=‖Lᵀx‖²。不定 B 特征值3,−1；半正定奇异 C 特征值2,0 有免费方向。A symmetric matrix is positive definite iff x^TAx>0, all eigenvalues, leading minors and pivots are positive, equivalently A=LL^T by Cholesky; indefinite and singular PSD examples show the boundary. 13/13.

## Day13 SVD入门 / SVD intro
- A=UΣVᵀ：旋转—拉伸—旋转，σ≥0 降序，σ² 是 AᵀA 特征值。Any matrix factors as rotate-stretch-rotate; sigma^2 are eigenvalues of A^T A.
- A=[[1,0],[1,1]]：σ=φ,1/φ≈1.618,0.618；‖A‖_F²=Σσ²=3；条件数 σ1/σ2=φ²≈2.618。Rank-1 truncation keeps 87.3% energy, spectral error = σ2 (Eckart-Young).
- 矩形 3×2 照样分解，秩=非零 σ 个数；对称半正定时 σ=特征值。Rectangular works too; rank counts nonzero singular values.

## Day14 PCA入门 / PCA intro
- 中心化后协方差特征分解：主成分正交，得分方差=λ，解释份额 λ/Σλ。Center, eigendecompose covariance; PC scores have variance lambda.
- C=[[5,2],[2,2]] λ=6,1，pc1 解释85.7%，秩1重构 MSE=λ2=1。Rank-1 reconstruction error equals the discarded eigenvalue.
- 不中心化、量纲不一都会带偏主成分，先中心化/标准化。Emotion valence-arousal PC1 explains 96.9% (overall intensity axis). 13/13.

## Day15 线代收尾检查点 / Linear algebra checkpoint
- 求解/逆/行列式/特征/正交投影/最小二乘/SVD/PCA 一套串通：A=[[2,1],[1,2]] det=3、λ=3,1 正交特征向量、trace/det 对账。Solve, inverse, determinant, eigen, projection, least squares, SVD and PCA checked as one system.
- 扰动最小二乘斜率1.5截距5/6；diag(3,1) 秩1保留90%能量；秩亏 [[1,2],[2,4]] 零空间 (2,-1)。Module 5 checkpoint passed 16/16.
