"""Reproduce the matched-case price and viability comparisons."""
from decimal import Decimal as D

# Results and Supplementary Table 6; both use JJ Elmore LP, 006, P90.
prose = [D(value) for value in ("20876", "16825", "25478", "21696")]
table = [D(value) for value in ("20876.0", "16611.9", "25747.5", "21639.5")]
differences = [reported - supplemental for reported, supplemental in zip(prose, table)]
assert sum(abs(value) > D("0.55") for value in differences) == 3
print("Results minus table:", ", ".join(map(str, differences)))
for label, numbers in (("Results", prose), ("Table 6", table)):
    reductions = [100 * (1 - numbers[base + 1] / numbers[base]) for base in (0, 2)]
    print(f"{label} reductions: {reductions[0]:.4f}%, {reductions[1]:.4f}%")
    assert all(D(10000) < value for value in numbers)
    assert numbers[0] < numbers[2] and numbers[1] < numbers[3]
assert table[1] < D(16700) < prose[1]
assert prose[2] < D(25600) < table[2]
print("16,700: clears Table 6 only (carbonation with sales)")
print("25,600: clears Results only (electrolysis without sales)")

