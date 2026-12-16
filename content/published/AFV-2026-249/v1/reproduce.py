"""Reconstruct the residential evacuation appraisal's resource-cost checks.

Amounts are millions of pounds of 2025/26 purchasing power. The transfer
and resource entries refer to the same purchase package and are not added
together. Additional resource-cost values are illustrative.
"""
from decimal import Decimal
from math import ceil


d = Decimal
expenditure = d("478")
reported_npsv = d("-29.9")
door_fitting = d("4.26") + d("6.44")
fatality_pv = d("14")
print("Table 8: equal purchaser payments and supplier receipts cancel.")
print(f"Door fitting labour cost from Tables 4 and 5: {door_fitting:.2f}m")
for name, additional_resource_cost in (
    ("As reported", d("0")),
    ("Restore stated fitting labour only", door_fitting),
    ("Illustrative: 25% of the package is additional resource cost", expenditure / 4),
    ("Illustrative: 50% of the package is additional resource cost", expenditure / 2),
    ("Illustrative: all purchase expenditure proxies additional resource cost", expenditure),
):
    npsv = reported_npsv - additional_resource_cost
    annual_fatalities = -npsv / fatality_pv
    print(f"{name}: NPSV {npsv:.2f}m")
    print(f"  Fatality-only break-even count per year: {annual_fatalities:.3f}, whole count {ceil(annual_fatalities)}")
