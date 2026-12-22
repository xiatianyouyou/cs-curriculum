# Day03 联合分布与协方差 Joint & covariance
联合表[[1/8,1/8],[1/8,5/8]]：边际(1/4,3/4)；P(Y=1|X=1)=5/6；5/8≠9/16不独立。
E[X]=E[Y]=3/4，E[XY]=5/8，Cov=1/16，Var=3/16，rho=1/3。
Var(X+Y)=3/16+3/16+2/16=1/2，直算S分布一致。独立时Cov=0；Cov(2X,Y)=2Cov。
相关≠因果：joy与care同现rho=1/3只是同步。
Evidence: joint_covariance.py 12/12.
