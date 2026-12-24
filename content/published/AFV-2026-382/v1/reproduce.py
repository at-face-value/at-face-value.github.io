from decimal import Decimal as D
rows = (
    ("All to date", "122.40","7.37","129.74","129.773"),
    ("All lifetime", "165.73","13.20","178.84","178.929"),
    ("LRS to date", "12.90",".29","13.17","13.194"),
    ("LRS lifetime", "22.09","1.55","23.59","23.643"),
)
for name,*vals in rows:
    primary,secondary,shown,detail = map(D,vals)
    discrepancy = primary+secondary-shown
    assert discrepancy > D(".015")
    print(f"{name}: components {primary+secondary}; summary {shown}; gap {discrepancy}; detailed {detail}")
cost, benefit, precision = map(D, ("1.294","23.643",".0005"))
print(f"Lifetime LRS ratios, detailed {benefit/cost:.6f}, summary {D('23.59')/cost:.6f}")
print(f"Detailed rounding bounds {(benefit-precision)/(cost+precision):.6f} to {(benefit+precision)/(cost-precision):.6f}")
