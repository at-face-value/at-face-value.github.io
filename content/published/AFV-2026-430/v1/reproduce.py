"""Replay the stated ten-year scenario in the 26 October 2026 working paper."""
from math import isclose

cost, savings, rate = 4.80, 0.55, 0.05
horizon = 10

def present_value(payment, years, discount):
    return sum(payment / (1 + discount) ** year for year in range(1, years + 1))

pv_factor = present_value(1, horizon, rate)
gross = present_value(savings, horizon, rate)
npv = gross - cost
payback = next(year for year in range(1, 50) if present_value(savings, year, rate) >= cost)
rate_gap = (57.68 - 57.18) / 100
implied_soles = 1412 * rate_gap
implied_savings = implied_soles * (2.75 / 10) * 0.20
assert isclose(round(gross, 2), 4.25)
assert payback == 12
assert 1412 * (rate_gap + 0.0001) < 10
print("Ten-year scenario at 5%, US dollars per enrolled student")
print(f"Gross benefit PV: {gross:.6f}")
print(f"Net present value: {npv:.6f}; benefit-cost ratio: {gross / cost:.6f}")
print(f"Simple payback: {cost / savings:.3f} years; discounted recovery: year {payback}")
print(f"Break-even annual savings: {cost / pv_factor:.6f}")
print(f"Undiscounted ten payments: {10 * savings:.2f}; gross PV implied by printed net: {3.05 + cost:.2f}")
print(f"Net with US$1.80 per student for workbook development: {gross - cost - 1.80:.6f}")
print(f"Interest assumed from displayed gap: {implied_soles:.2f} soles per active borrower-year")
print(f"Conditional net using that amount: {implied_savings * pv_factor - cost:.6f}")
