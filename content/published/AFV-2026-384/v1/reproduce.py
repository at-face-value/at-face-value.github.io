from decimal import Decimal as D
gross,cost,earlier_gross,earlier_cost = map(D, ("110.91","-21.49","110.66","-21.44"))
scenario_mean = sum(map(D,("89.42","61.69","117.15")))/3
assert scenario_mean == gross+cost
print(f"Final weighted net by components AUDm {gross+cost}, equal-weight mean {scenario_mean}")
print(f"Earlier weighted net AUDm {earlier_gross+earlier_cost}")
print(f"Difference AUDm {scenario_mean-earlier_gross-earlier_cost}; rounding allowance 0.015")
