"""Reconstruct Defra's stated proportional consumer-time sensitivity.

All money values are millions of pounds. Table 23 figures are in 2023
prices. Table 25 uses 2019 prices and a 2020 present-value base.
"""
from decimal import Decimal


def d(value):
    return Decimal(str(value))


households_m = d("24.2")
wage = d("15.88")
table23_consumer_costs = [d(x) for x in ("69.9", "279.4", "319.4", *["359.3"] * 7)]
discount_factor = d("1.035")

print(f"Annual cost at 56 minutes per household: {households_m * wage * 56 / 60:.3f}m")
for seconds, annual_hours_printed, annual_cost_printed in (
    (45, d(40) / 60, d(299)),
    (127, d("2.2"), d(1035)),
):
    proportional_cost = table23_consumer_costs[-1] * seconds / 60
    print(f"At {seconds} seconds, annual cost from fixed transaction counts: {proportional_cost:.3f}m")
    print(f"  Annual cost from stated hours per household: {households_m * wage * annual_hours_printed:.3f}m")
    print(f"  Hours per household implied by stated cost: {annual_cost_printed / (households_m * wage):.3f}")
base_pv = sum(cost / discount_factor**year for year, cost in enumerate(table23_consumer_costs))
extra_pv = base_pv * (d(127) / 60 - 1)
print("2027 present values in 2023 prices, 2027 is year zero")
print(f"  Table 23 base consumer time: {base_pv:.3f}m")
print(f"  Increment in the 127-second case: {extra_pv:.3f}m")
print("Table 25 base case, 2019 prices and 2020 present value")
print(f"  Reported benefits minus reported costs: {13759 - 9795}m")
print(f"  Reported benefits divided by reported costs: {d(13759) / 9795:.6f}")
