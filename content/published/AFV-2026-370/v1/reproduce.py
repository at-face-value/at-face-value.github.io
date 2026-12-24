from decimal import Decimal as D
multipliers = [D("1.2")/D(".8"), D(".8")/D("1.2"), D("1.1")/D(".9"), D(".9")/D("1.1")]
data = (
    ("Inorganic HYV", 115000, 55850, "2.06", ("3.09","1.32","2.51","1.68")),
    ("Inorganic traditional",156000,52500,"2.97",("4.46","1.98","3.63","2.42")),
    ("Organic traditional",165000,49000,"3.37",("5.06","2.25","4.11","2.74")),
    ("Inorganic semi-dwarf",204000,53700,"3.80",("5.70","2.28","4.51","3.10")),
    ("Organic semi-dwarf",195000,49700,"3.92",("5.89","2.61","4.74","3.26")),
)
count = nominal = 0
for name,b,c,base,published in data:
    for observed,m in zip(map(D,published),multipliers):
        result = D(b)/D(c)*m
        tolerance = D(".005")*(1+m)
        residual = observed-D(base)*m
        robust = abs(residual) > tolerance + D("1e-24")
        count += robust
        nominal += result.quantize(D(".01")) != observed
        print(f"{name}: reported {observed}, result {result:.6f}, robust difference {robust}")
print(f"Rounded differences {nominal}; beyond display-rounding allowance {count}")
assert count == 7 and nominal == 13
