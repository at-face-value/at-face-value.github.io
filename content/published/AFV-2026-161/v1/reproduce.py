"""Audit Table 7 deterministic and probabilistic comparator inputs."""
from decimal import Decimal as D

cost_a, cost_b = D(383468), D(228117)
increment = cost_a - cost_b
effect = D("3.14") - D("2.79")
published = D(140607)
low = (increment - 1) / (effect + D(".01"))
high = (increment + 1) / (effect - D(".01"))
print(f"Deterministic incremental cost CAD {increment:,.0f}; incremental QALYs {effect:.2f}")
print(f"Deterministic arm quotient: CAD {increment/effect:,.2f} per QALY")
print(f"Rounding envelope: CAD {low:,.2f} to {high:,.2f}")
print(f"Comparator cost implied by printed deterministic ICER at displayed effect: CAD {cost_a-published*effect:,.2f}")
required_probabilistic_effect = D(383557 - 334305) / D(141006)
print(f"Probabilistic effect implied by printed ratio: {required_probabilistic_effect:.5f}")
assert published < low
assert D(".34") < required_probabilistic_effect < D(".36")
