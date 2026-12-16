"""Check the period and total identities in Canada Gazette SOR/2025-88."""
from decimal import Decimal as D

parts = tuple(map(D, ("290.8", "3.9", "6.5", "91.6")))
summary, cost, reported_net = map(D, ("382.8", "75.5", "317.3"))
detailed = sum(parts)
print(f"2036–2040 benefits from components: CAD {detailed}m")
print(f"2036–2040 benefits from net plus cost: CAD {reported_net+cost}m")
print(f"Net impact if using displayed summary benefits: CAD {summary-cost}m")
net = D("1501.4") - D("1202.3")
print(f"Full-period net from the published totals: CAD {net}m")
assert detailed == reported_net+cost and detailed-summary == 10
assert net == D("299.1")
