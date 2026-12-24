"""Reproduce Fig. 5 and the replacement interval scenarios (Python 3.10+)."""
from datetime import date
from decimal import Decimal as D

# Supplementary Information, pp. S42–S46; Fig. 4d and Fig. 5 source data.
months, days_per_month = D(120), D(15)
revenue, other_costs, facility = D("1124.60"), D("189.50"), D(762)
catalyst, octanol = D("2645.70"), D(196)
dispersion = catalyst + octanol
contribution = revenue - other_costs

def profit(interval):
    return months * (contribution - dispersion / interval) - facility

assert round(catalyst / 6) == 441
assert round(octanol / 6, 1) == D("32.7")
assert round((other_costs + facility / months + dispersion / 6), 1) == D("669.5")
assert round(profit(6) / months, 1) == D("455.1")
assert round(profit(6) / 1000, 2) == D("54.62")
assert D("461.50") * months - facility == D(54618)
assert [profit(i).quantize(D("1")) for i in (3, 6, 12, 24)] == [-2218, 54616, 83033, 97242]

for interval in (3, 6, 12, 24):
    print(f"{interval:2d} calendar months | {interval * days_per_month:3} operating days | USD {profit(interval):,.2f}")

for interval in (12, 24):
    print(f"6 to {interval} calendar months: {(profit(interval) / profit(6) - 1) * 100:.2f}%")
switch = dispersion / (contribution - facility / months)
span = (date(2025, 4, 28) - date(2025, 1, 5)).days + 1
print(f"Prorated-cost break-even: {switch:.4f} calendar months; {switch * days_per_month:.2f} operating days")
print(f"Fig. 4d: 30 operating days across {span} calendar days inclusive")

