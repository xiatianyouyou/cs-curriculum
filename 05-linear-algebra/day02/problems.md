# Day 2 Problems — Gaussian Elimination / 高斯消元

1. Solve 2x−y=0, −x+2y=3 by elimination; verify Ax=b. → (1,2) ✓
2. Solve the 3×3 [[2,1,−1],[−3,−1,2],[−2,1,2]]x=(8,−11,−3). → (2,3,−1) ✓
3. Why swap rows when the pivot is 0? [[0,1],[1,0]]x=(5,7) → (7,5) ✓
4. When is a matrix singular? [[1,2],[2,4]]: row2=2·row1, no pivot in col 2 → no unique solution ✓
5. Recover emotion weights w from counts·w=scores (3 samples) → w=(2,1,−2) ✓
6. 4×4 round trip with known x. ✓

Evidence: elimination.py 14/14 (exact Fraction arithmetic).
