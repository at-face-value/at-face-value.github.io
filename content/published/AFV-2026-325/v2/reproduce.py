from decimal import Decimal as D
low, high = D("5834.05")/D(".00195"), D("5834.15")/D(".00185")
matches = []
for treatment in range(38):
    for control in range(41):
        effect = D(control)/226-D(treatment)/262
        if round(effect,4) == D(".0019"):
            matches.append((treatment,control,effect))
assert len(matches) == 1
treatment,control,effect = matches[0]
cost = D("45851.30")-D("40017.25")
assert round(cost/effect/1000,1) == D("3030.2")
assert D("5834.1")/D("3030.2") > 1
print(f"Direct quotient EUR {D('5834.1')/D('.0019'):,.2f}; rounding-only range EUR {low:,.2f} to {high:,.2f}")
print(f"Inferred counts {treatment}/262 and {control}/226; EUR {cost/effect:,.2f} per event")

print(f'Admission difference: EUR {33199.50-27960.00:,.2f}')
print(f'Post-discharge difference: EUR {8037.10-8035.70:,.2f}')
print(f'Neonatal inpatient difference: EUR {31554.80-26453.10:,.2f}')
