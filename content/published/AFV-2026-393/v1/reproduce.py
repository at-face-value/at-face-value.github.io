net = [-.10,-1.15,-2.34,-.87,-.78,3.82,.95,.83,.52,.88,.97,1.13,.81,1.09,.77,1.53]

def npv(r,values):
    return sum(v/(1+r)**t for t,v in enumerate(values))

def irr(values):
    lo,hi=.12,.25
    for _ in range(60):
        m=(lo+hi)/2
        if npv(m,values)>0:
            lo=m
        else:
            hi=m
    return (lo+hi)/2

for label,values in (("Printed flows",net),("Without 2027",net[:-1])):
    print(f"{label}: NPV USDm {npv(.12,values):.6f}; IRR {irr(values):.6%}")
    assert npv(.12,values)>0
print(f"Literal heading NPV USDm {npv(.12,[-v for v in net]):.6f}")
shifted = npv(.12, net)/1.12
bound = sum(.005/1.12**t for t in range(1,len(net)+1))
print(f"First-row-at-year-end NPV USDm {shifted:.6f}; rounded-flow allowance +/-{bound:.6f}")
assert shifted-bound < .88 < shifted+bound
