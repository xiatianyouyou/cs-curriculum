# Problems — Module 6 Day 18
1. Input 224, kernel 7, stride 2, pad 3: output? ((224+6-7)//2+1 = 112. Verified in code configs.)
2. Why does weight sharing help generalization beyond fewer params? (Each filter sees every position as training data — effectively far more examples per parameter; equivariance is a correct prior for images.)
3. Conv vs true mathematical convolution sign flip? (CNN cross-correlation doesn't flip the kernel; since weights are learned, flipping is absorbed into learning — Sobel response -4 here vs +4 flipped, magnitude same.)
4. What does pooling lose? (Exact position within the window; max pool keeps strongest response, avg keeps mean — invariance bought with spatial precision.)
All verified in cnn_intro.py 12/12.
