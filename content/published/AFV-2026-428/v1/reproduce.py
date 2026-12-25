from itertools import combinations

costs = {year: 394.83/8 for year in range(1,9)}
benefit_years = range(9,29)

def pv(flows, rate):
    return sum(value/(1+rate)**year for year,value in flows.items())

def stress(flows):
    return .8*pv(flows,.18)-1.2*pv(costs,.18)

def irr(flows):
    low, high = 0., 1.
    for _ in range(60):
        middle = (low+high)/2
        if pv(flows,middle) > pv(costs,middle):
            low = middle
        else:
            high = middle
    return (low+high)/2

level = (773+pv(costs,.09))/pv(dict.fromkeys(benefit_years,1),.09)
base = dict.fromkeys(benefit_years,level)
assert round(100*irr(base)) == 24
print(f"Level annual non-carbon benefits {level:.6f}; IRR {irr(base):.6%}; joint stress {stress(base):.6f} USDm")
eligible = []
target_npv, target_irr = 773+pv(costs,.09), pv(costs,.24)
for first, second in combinations(benefit_years,2):
    a,b = ((1.09)**(-year) for year in (first,second))
    c,d = ((1.24)**(-year) for year in (first,second))
    determinant = a*d-b*c
    x = (target_npv*d-target_irr*b)/determinant
    y = (a*target_irr-c*target_npv)/determinant
    if min(x,y) >= 0:
        flows = {first:x,second:y}
        assert abs(pv(flows,.09)-target_npv) < 1e-8 and abs(pv(flows,.24)-target_irr) < 1e-8
        eligible.append((stress(flows),first,second,x,y))
assert min(eligible)[0] < 0 < max(eligible)[0]
for label, bound in (("Lower",min(eligible)),("Upper",max(eligible))):
    print(f"{label} bound {bound[0]:.6f} USDm, t={bound[1]},{bound[2]}, flows {bound[3]:.6f},{bound[4]:.6f}")
unit_carbon = {year:1.0225**(year-9) for year in benefit_years}
for name, target, stated_irr in (("Low carbon",7526,54),("High carbon",14199,66)):
    scale = (target-773)/pv(unit_carbon,.09)
    flows = {year:level+scale*unit_carbon[year] for year in benefit_years}
    assert abs(pv(flows,.09)-pv(costs,.09)-target) < 1e-7 and round(100*irr(flows)) == stated_irr
    print(f"{name}: IRR {irr(flows):.6%}; joint stress NPV {stress(flows):.6f} USDm")
