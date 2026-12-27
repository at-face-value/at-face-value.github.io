"""Recompute cumulative savings from the printed annual column in Table 3."""
from itertools import accumulate

annual = [5268934, 10537868, 15806802, 21075736, 26344670]
reported = [5268934, 15806802, 26344671, 36882539, 47420407]

print("Year | Annual savings | Published cumulative | Sum through year (EUR)")
for year, (value, published, cumulative) in enumerate(zip(annual, reported, accumulate(annual)), 1):
    print(f"{year} | {value:,} | {published:,} | {cumulative:,}")
assert max(abs(a + b - c) for a, b, c in zip(annual, annual[1:], reported[1:])) == 1
assert 102042500 - 75697830 == annual[-1]
print(f"Five-year difference: {sum(annual)-reported[-1]:,}")
