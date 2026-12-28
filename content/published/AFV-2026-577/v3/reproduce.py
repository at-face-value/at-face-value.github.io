annual = [9000,8370,7722,7052,6364]
seed = 20000
print(f'Five printed operating lines USD {sum(annual):,}')
print(f'After seed debit and before recovery USD {sum(annual)-seed:,}')
flows = [-seed,*annual[:-1],annual[-1]+seed]
lo,hi = 0.0,1.0
for _ in range(70):
    mid=(lo+hi)/2
    if sum(v/(1+mid)**i for i,v in enumerate(flows))>0:
        lo=mid
    else:
        hi=mid
print(f'Five-year IRR with principal recovery: {(lo+hi)/2:.6%}')
