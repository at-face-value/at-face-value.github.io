"""Reproduce the Table 37 percentage comparisons at 100% coverage."""
from decimal import Decimal as D

comprehensive, delivery, expansion = map(D, (20120192, 10757946, 26731359))
remaining = 100 * delivery / comprehensive
reduction = 100 - remaining
expansion_reduction = 100 * (1 - delivery / expansion)
assert round(remaining, 1) == D("53.5")
assert round(reduction, 1) == D("46.5")
assert round(expansion_reduction, 1) == D("59.8")
assert round((comprehensive-delivery) / D(10**6), 1) == D("9.4")
print(f"Remaining against scenario 1: {remaining:.4f}%")
print(f"Reduction against scenario 1: {reduction:.4f}%; EUR {comprehensive-delivery:,}")
print(f"Reduction against scenario 3: {expansion_reduction:.4f}%; EUR {expansion-delivery:,}")

