from decimal import Decimal as D
from itertools import combinations
capital, savings = D(23467), D("1706.64")
factor = sum(D("1.04")**-t for t in range(1,26))
base=savings*factor-capital
assert round(base)==3194
for shock in map(D,("0",".15","-.15")):
    result=savings*factor-capital*(1+shock)
    print(f"CAPEX shift {shock:+.0%}: NPV EUR {result:,.2f}")
assert savings*factor-capital*D("1.15") < 0
midpoints=(9954,7161,4503,1849)
exposure=D(4967-1421)/D(".30")
best=min((sum(group) for n in range(1,5) for group in combinations(midpoints,n)), key=lambda item: abs(item-exposure))
assert best==11803
print(f"Implied exposure EUR {exposure:.2f}; closest component subset EUR {best}; break-even uplift {base/capital:.4%}")
print(f"Required annual offset adverse case EUR {(D(1421)+capital*D('1.15'))/factor-savings:.2f}")
