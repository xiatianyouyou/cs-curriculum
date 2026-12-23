# Problems — Module 6 Day 17
1. Why does one shared lr fail on unstandardized features? (Curvature differs by scale^2; lr safe for big feature is glacial for small.)
2. Prove zero-init hidden units stay identical. (Same weights -> same activations -> same gradients -> same update; induction.)
3. Why 1/sqrt(fan_in)? (Var of sum of fan_in terms each var sigma^2 is fan_in*sigma^2; set =1 to preserve activation variance.)
4. Train MSE down but test MSE up means what, and name two fixes. (Overfitting; ridge/weight decay, more data, smaller model, early stopping.)
All verified in nn_training.py 10/10.
