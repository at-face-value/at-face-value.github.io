"""Recompute deterministic ICER using the PROMISE published arm totals.

Viani et al. (2025), doi:10.1016/j.dialog.2025.100241, Abstract and sections 2, 3 and 4.
Python 3 standard library only.
"""
from decimal import Decimal as D

delta_cost = D("102933") - D("141971")
delta_qaly = D("20.45") - D("16.87")
reported = D("-22857")
actual = delta_cost / delta_qaly
lower = (delta_cost - 1) / (delta_qaly - D("0.01"))
upper = (delta_cost + 1) / (delta_qaly + D("0.01"))
print(f"Incremental cost: USD {delta_cost:,.0f}")
print(f"Incremental QALYs: {delta_qaly}")
print(f"ICER: USD {actual:,.2f} per QALY")
print(f"Input-rounding bounds: USD {lower:,.2f} to {upper:,.2f} per QALY")
print(f"Effect implied by printed ICER and cost: {delta_cost/reported:.5f} QALYs")
print(f"Cost implied by printed ICER and effect: USD {reported*delta_qaly:,.2f}")
assert reported < lower <= actual <= upper
assert delta_cost < 0 < delta_qaly
