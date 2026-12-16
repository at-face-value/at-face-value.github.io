"""Check the joint return claims in World Bank P164771, Annex 4 Tables 1-2."""
from decimal import Decimal as D

nominal_cost = D("58.71")  # US$ million
reported_npv = D("72.28")
reported_bcr = D("2.59")
reported_irr = D(".097")
discount_rate = D(".10")
last_cost_period = 7  # 2019-25, allowing either period zero or period one start
common_basis_cost = reported_npv / (reported_bcr - 1)
max_value_ratio = ((1 + discount_rate) / (1 + reported_irr)) ** last_cost_period
min_value_ratio = 1 + reported_npv / nominal_cost
# Extend the comparison for an IRR rounded to one tenth of a percentage point.
max_rounded_bound = ((1 + discount_rate) / (1 + D(".0965"))) ** last_cost_period
assert max_rounded_bound < min_value_ratio < reported_bcr

print(f"Cost PV implied by the reported NPV and BCR: US${common_basis_cost:.6f} million")
print(f"Benefit PV on that same basis: US${common_basis_cost + reported_npv:.6f} million")
print(f"Maximum BCR at 10% if IRR is 9.7% and all costs occur by period seven: {max_value_ratio:.6f}")
print(f"Maximum bound allowing displayed IRR rounding: {max_rounded_bound:.6f}")
print(f"Minimum 10% BCR given the reported NPV and nominal cost ceiling: {min_value_ratio:.6f}")
print(f"IRR shortfall relative to the 10% selected rate: {(discount_rate - reported_irr) * 100:.1f} percentage points")
