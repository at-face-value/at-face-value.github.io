"""Reproduce the World Bank ICR00111 Tables 6–9 comparisons."""
from decimal import Decimal as D

benefits, costs = D("570.16"), D("138.47")
base = benefits - costs
discount_two, discount_twelve, printed_twelve = D("838.62"), D("151.19"), D("431.7")
base_twelve = D("1.06") / D("1.12")
base_two = D("1.06") / D("1.02")
k = min((1 - base_twelve**year) / (base_two**year - 1) for year in range(1, 21))
bound = base - k * (discount_two - base) + costs * (1 - base_twelve**20)
gap = printed_twelve - discount_twelve
assert base == D("431.69")
assert gap == D("280.51") and gap > D("0.055")
assert D("0.57629") <= k
assert 0 < discount_twelve < bound < printed_twelve
print(f"6% base {base}, benefit-cost ratio {benefits/costs:.4f}")
print(f"Costs up 10%: {benefits-D('1.10')*costs}; benefits down 10%: {D('.90')*benefits-costs}")
print(f"12% discrepancy: {gap} US$ million")
print(f"Minimum benefit-loss ratio: {k:.9f}; conditional upper bound: {bound:.6f} US$ million")

