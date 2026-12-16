"""Reproduce AMION / WMCA's March 2025 Cultural Pillar benefit table."""
from decimal import Decimal as D

# Table 4-2 (pp. 77-78), in thousands of pounds, in source row order.
components = [1034, 639, 6, 3, 40, 767, 1368, 8, 873, 352, 551]
printed_benefit = D(5996)  # Tables 4-2 and 4-5
printed_cost = D(4194)     # Table 4-5
printed_npsv = D(1799)     # Table 4-5
subtotal = sum(components)
rounding = D(".5") * (len(components) + 1)
amount_to_reconcile = printed_benefit - subtotal
assert amount_to_reconcile > rounding
assert D(1) < subtotal / printed_cost < printed_benefit / printed_cost < D("1.5")

print(f"Table 4-2: {len(components)} entries total GBP {subtotal:,.0f} thousand")
print(f"Amount needed to reconcile the displayed total: GBP {amount_to_reconcile:,.0f} thousand")
print(f"Gap as share of reported benefit: {amount_to_reconcile / printed_benefit:.3%}")
print(f"Maximum gap from nearest-thousand rounding: GBP {rounding:,.0f} thousand")
print(f"Table 4-5 totals yield BCR {printed_benefit / printed_cost:.6f}")
print(f"Using only the visible benefit amounts yields BCR {subtotal / printed_cost:.6f} "
      f"and NPSV GBP {subtotal - printed_cost:,.0f} thousand")
print(f"Table 4-5's printed totals subtract to GBP {printed_benefit - printed_cost:,.0f} thousand "
      f"versus its printed GBP {printed_npsv:,.0f} thousand")
