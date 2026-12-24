components = [9450,4800,28105,107800]
total = sum(components)
alternative = total-components[0]+19500/2
assert alternative == 150455 and alternative-total == 300
for amount in (total,alternative):
    print(f"Annual benefit AUD {amount:,.0f}; nominal 10-year net return {(10*amount-53300)/53300:.6%}")
print(f"Original checked cost AUD 19500; half cost AUD {19500/2:.0f}")
