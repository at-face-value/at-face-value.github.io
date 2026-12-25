from decimal import Decimal as D

specs = (("South West",26800000,100,380000,".05",133885,820),
         ("North East",31000000,70,293473,".06",155003,435))
for name, grant, sold, price, growth, unit_cost, reported in specs:
    ceiling = (grant+sold*price*(1+D(growth))**5)/unit_cost
    assert ceiling < reported
    print(f"{name}: ceiling {ceiling:.6f}; reported {reported}; gap at least {reported-ceiling:.6f}")
benefits,costs = D("2.76"),D("1.24")
print(f"National break-even share {costs/benefits:.6%}, full-retention headroom GBP {benefits-costs:.2f}bn")
