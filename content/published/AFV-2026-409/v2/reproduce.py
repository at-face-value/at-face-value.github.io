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

operating_costs = (86861165,88494474,160525686)
for operating,direct,indirect,working in zip(operating_costs,(18376821,18985138,33033073),(11026092,11391082,19819843),(2411039,2490850,4333939),strict=True):
    other = indirect+432580+working
    print(f'Mixed treatment USD {operating+direct/16+other:,.4f}; spread included stocks USD {operating+(direct+other)/16:,.4f}')

published_costs = (101879427, 103995557, 187176615)
direct_costs = (18376821,18985138,33033073)
other_capital = (13869711,14314512,24586362)
investment_stocks = (51064397,52740432,91445303)
def premium(costs):
    tandem = sum(receipts) - costs[0]
    conventional = sum(receipts) - sum(costs[1:])
    return tandem / conventional - 1
included = [op+(direct+other)/16 for op,direct,other in zip(operating_costs,direct_costs,other_capital,strict=True)]
broader = [op+stock/16 for op,stock in zip(operating_costs,investment_stocks,strict=True)]
for label, costs in (("published",published_costs),("included stocks",included),("broader stocks",broader)):
    print(label, tuple(round(cost,2) for cost in costs), f"net revenue premium {premium(costs):.4%}")
