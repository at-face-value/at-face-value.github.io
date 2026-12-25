"""Reproduce the HSE training cost and pooled conditional risk comparisons."""
from decimal import Decimal as D

n, deaths, survivors = D(569), D(9), D(560)  # Table 3.2
train = sum(map(D,(15570,9595,90041,6994)))  # Table 4.2
cost = train+D(281822)+D(15992)  # Table 4.5
benefits=D(968550)
unit=benefits/(D(".0395")*survivors)
assert train==122200 and cost==420014 and benefits-cost==548536
print(f"Training EUR {train:,.2f}; cost EUR {cost:,.2f}; return {benefits/cost:.6f}; net EUR {benefits-cost:,.2f}")
print(f"Implied common within-period productivity value EUR {unit:,.4f} per avoidable death")
for p in map(D,(".02",".0395",".06",".10")):
    a,b=p*survivors,p*n-deaths
    print(f"{p:.2%}: survivor {a:.4f}, all recipients {b:.4f}; productivity EUR {a*unit:,.2f}, {b*unit:,.2f}")
    print(f"      net after stated corrected programme cost EUR {a*unit-cost:+,.2f}, {b*unit-cost:+,.2f}")
    if p==D(".02"): assert b*unit<cost<a*unit
    if p==D(".0395"): assert b*unit>cost
print(f"Break-even under the survivor interpretation {cost/(unit*survivors):.4%}")
print(f"Break-even under the all-recipient interpretation {(deaths+cost/unit)/n:.4%}")
print("Pooled assumptions only; no identified causal effect or lifetime/welfare comparison.")
