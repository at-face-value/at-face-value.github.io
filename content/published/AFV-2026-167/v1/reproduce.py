"""Check the uniform primary-school scale-up in Angrist et al. Section 6."""
from decimal import Decimal as D

population, reach, cost, benefit = D(467_000_000), D(".90"), D("17.97"), D(1160)
covered = population * reach
scale = D(1_000_000_000)
print(f"Students reached: {covered:,.0f}")
print(f"Aggregate cost: USD {covered*cost/scale:.6f} billion")
print(f"Future earnings PV rounded-input reconstruction: USD {covered*benefit/scale:.6f} billion")
print(f"Full component-average benefits: USD {covered*D(815+1724+940)/3/scale:.6f} billion")
print(f"Per-student ratio: {benefit/cost:.4f}; printed aggregate quotient: {D(467)/D('7.6'):.4f}")
lower = (population-D(500_000)) * (reach-D(".005")) * (benefit-D(".5"))
upper = (population+D(500_000)) * (reach+D(".005")) * (benefit+D(".5"))
print(f"Generous input-rounding range: USD {lower/scale:.3f} to {upper/scale:.3f} billion")
print(f"Coverage to reach USD 467 billion at published unit gain: {D(467_000_000_000)/benefit/population:.2%}")
print(f"Per-student gain needed for USD 467 billion at published reach: USD {D(467_000_000_000)/covered:,.2f}")
assert lower > D("467.5")*scale
