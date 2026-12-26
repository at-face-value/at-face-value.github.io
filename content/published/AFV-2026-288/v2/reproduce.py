cost = 13049859.42
trips = 235140 - 202080
print(8230/235140, 7073/202080, cost/11276.61)
print(trips*.035, cost/(trips*.04))

# Mohd Hassan et al., Table 4, keeping the published annual provider cost delta.
extra_trips = 235140 - 202080
cost_delta = 13049859.42
life_threshold = 40000
from math import ceil
print(f"Effective responses modelled: {extra_trips:,}; annual lives needed: {cost_delta/life_threshold:.6f}")
print(f"At all modelled trips, required net risk difference: {100*cost_delta/life_threshold/extra_trips:.6f} percentage points")
print(f"At illustrative fixed 3.5% net risk difference, effective responses needed: {ceil(cost_delta/life_threshold/.035):,}")
