benefits, costs = 2591428, 2525351
tab_contribution, developer = 52188, 107000
mortality_gap = 1345706 - 1076514
assert round(benefits/costs,2) == 1.03
assert round((benefits+2*tab_contribution)/costs,2) == round(benefits/(costs-developer),2) == 1.07
print(f"Core BCR {benefits/costs:.6f}; NPV GBP {benefits-costs:,}")
print(f"Contribution sign and cost treatments {(benefits+2*tab_contribution)/costs:.6f} and {benefits/(costs-developer):.6f}")
print(f"Mortality gap GBP {mortality_gap:,}, {mortality_gap/benefits:.3%} of core PVB; substituted BCR {(benefits+mortality_gap)/costs:.6f}")
