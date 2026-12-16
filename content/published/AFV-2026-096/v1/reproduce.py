"""Audit strategy totals and differences in Starinieri et al., Table 3."""
from decimal import Decimal as D

base, optimal, printed_gain = 1854238, 1874485, 21110
extra_cost = D(186875449)
threshold = D(100000)
gain = optimal - base
print(f"QALY change derived from published strategy totals: {gain:,}")
print(f"Change printed in Difference row: {printed_gain:,}; excess {printed_gain-gain:,}")
print(f"Ratio using published incremental cost and subtraction of QALY totals: {extra_cost/gain:,.3f}")
print(f"Ratio using published incremental cost and Difference row gain: {extra_cost/printed_gain:,.3f}")
print(f"Net monetary benefit at $100,000 using the derived gain: {threshold*gain-extra_cost:,.0f}")
print(f"Net monetary benefit at $100,000 using the printed Difference row gain: "
      f"{threshold*printed_gain-extra_cost:,.0f}")
assert printed_gain-gain == 863
assert round(extra_cost/gain) == 9230
assert round(extra_cost/printed_gain) != 9230
