gross = [8979.21*15,4645.85*15]
cost, other_cost = 101879427, 103995557+187176615
prices = [1720,7000]
receipts = [221761417,439010000]
sold = [value/price for value,price in zip(receipts,prices)]
mass90 = sum(gross)*.9
equal_receipts = sum(mass*.9*price for mass,price in zip(gross,prices))
assert round(cost/mass90) == 554
print(f"90%-basis tonnes {mass90:.3f}, unit cost USD {cost/mass90:.6f}; sales-basis tonnes {sum(sold):.3f}, unit cost USD {cost/sum(sold):.6f}")
print(f"Implicit saleable shares {sold[0]/gross[0]:.6%}, {sold[1]/gross[1]:.6%}")
for revenue in (sum(receipts),equal_receipts):
    print(f"Tandem net USD {revenue-cost:.0f}; conventional net USD {revenue-other_cost:.0f}; difference USD {other_cost-cost:,}")
