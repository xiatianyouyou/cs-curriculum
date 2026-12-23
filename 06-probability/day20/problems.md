# Problems — Module 6 Day 20 (LSTM/GRU)

1. f=0.9 constant, gradient after 50 steps? 0.9^50 ≈ 0.00515. f=0.99? ≈0.605.
   Small forget-gate changes compound hugely — that is the point of learning f.
2. Why addition for cell state instead of tanh squashing each step?
   Derivative of c_t wrt c_{t-1} is just f_t (no tanh' <=1 factor, no Whh),
   so a near-1 f gives an almost identity gradient path.
3. Params d_in=10, d_h=20: LSTM 4*((30)*20+20)=2480; GRU 3*620=1860.
4. GRU z~1 / z~0 extremes? z~1: h unchanged (remember); z~0: h=candidate
   (overwrite). Verified in lstm_gru.py.
5. Forget bias init +1: sigmoid(1)=0.73 initial retention per step instead of
   0.5, so early training can already carry signal ~10 steps (0.73^10≈0.043,
   numeric-checked) while gates learn.
