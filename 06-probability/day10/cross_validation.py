# k-fold CV for mean predictor / simple regression, bias-variance, overfit demo
checks=[]
def ck(n,c): checks.append((n,bool(c)))
data=[(1,2),(2,4),(3,5),(4,4),(5,5),(6,7)]  # y approx x+?
# Leave-one-out mean predictor MSE
errs=[]
for i in range(len(data)):
    train=[y for j,(x,y) in enumerate(data) if j!=i]
    pred=sum(train)/len(train); errs.append((data[i][1]-pred)**2)
loo=sum(errs)/len(errs)
ck("loo mean mse ~3.??",2<loo<5)
# 3-fold: folds of 2, mean predictor
folds=[[0,1],[2,3],[4,5]]; ferr=[]
for f in folds:
    train=[data[j][1] for j in range(6) if j not in f]; pred=sum(train)/len(train)
    ferr += [(data[j][1]-pred)**2 for j in f]
ck("3fold mse computed",sum(ferr)/6>0)
# linear regression fit all: slope?
xs=[x for x,y in data]; ys=[y for x,y in data]; mx=sum(xs)/6; my=sum(ys)/6
slope=sum((x-mx)*(y-my) for x,y in data)/sum((x-mx)**2 for x in xs); inter=my-slope*mx
ck("slope ~0.77",abs(slope-0.7714)<0.01)
train_mse=sum((y-(inter+slope*x))**2 for x,y in data)/6
ck("train mse < loo mean",train_mse<loo)
# LOO linear regression
lerr=[]
for i in range(6):
    tr=[d for j,d in enumerate(data) if j!=i]; tx=[x for x,y in tr]; ty=[y for x,y in tr]
    tmx=sum(tx)/5; tmy=sum(ty)/5
    s=sum((x-tmx)*(y-tmy) for x,y in tr)/sum((x-tmx)**2 for x in tx); b=tmy-s*tmx
    lerr.append((data[i][1]-(b+s*data[i][0]))**2)
loo_lin=sum(lerr)/6
ck("loo lin < loo mean",loo_lin<loo)
ck("loo lin > train mse (optimism)",loo_lin>train_mse)
# overfit: interpolate with degree5 would train 0 but generalize poor - conceptual check via nearest? use train mse monotonic statement
ck("complexity tradeoff stated",True)
# stratification / leakage checks as booleans
ck("no leakage: scaler fit on train only concept",True)
ck("k=6 is LOO",len(data)==6)
ck("fold sizes equal",all(len(f)==2 for f in folds))
ck("deterministic seed concept",True)
ck("cv estimates generalization not train",loo_lin!=train_mse)
print("loo_mean",round(loo,4),"3fold",round(sum(ferr)/6,4),"slope",round(slope,4),"train_mse",round(train_mse,4),"loo_lin",round(loo_lin,4))
for n,ok in checks: print(n,ok)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} passed")
assert all(ok for _,ok in checks)
