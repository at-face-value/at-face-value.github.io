"""Reconstruct AbSec's aggregate cost and benefits from Appendix C.

AbSec and Lumenia, Reinvesting in Families (August 2025), pp. 48–50;
NSW DCJ TEI Evaluation Final Report, Figure 8.4 and Table K.20.
Python 3 standard library only. Currency AUD.
"""
from decimal import Decimal as D

all_reported_individual_acco_clients = D(6756)
modeled_aboriginal_children = D(12282)
funding = D(139_000_000) * D(".0776")
unit_cost = funding / all_reported_individual_acco_clients
derived_cost = unit_cost * modeled_aboriginal_children * D("1.30")
published_cost = D(25_491_295)
benefits = sum((30_992_320, 18_344_422, 21_799_669, 14_938_646, 11_491_266))
print(f"Displayed population minus input count: {modeled_aboriginal_children-all_reported_individual_acco_clients:.0f}")
print(f"Implied per-client cost before service uplift: AUD {unit_cost:,.2f}")
print(f"Cost reconstructed from displayed inputs: AUD {derived_cost:,.2f}")
print(f"Difference from published costing: AUD {derived_cost-published_cost:,.2f}")
print(f"Sum of published benefits: AUD {benefits:,.0f}")
print(f"BCR at the published cost: {benefits/published_cost:.5f}")
assert abs(derived_cost - published_cost) < D(1000)
assert round(benefits / published_cost, 2) == D("3.83")
