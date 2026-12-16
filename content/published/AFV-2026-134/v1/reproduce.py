"""Test a common-sample payback/NPV constraint in Iuga et al. (2026).

doi:10.3389/fpubh.2026.1801439, Eqs 1–3 and Table 1.
Python 3 standard library only.
"""
from decimal import Decimal as D

annuity = sum(D("1.03") ** -year for year in range(1, 11))
mean_saving, sd_saving = D(37471), D(12845)
mean_payback, sd_payback = D("3.12"), D("1.24")
published = D(238803)
covariance = mean_saving * (annuity - mean_payback) - published
cap = sd_saving * sd_payback
def rounded_upper(factor):
    return (mean_saving + D(".5")) * (factor - mean_payback + D(".005")) + (
        sd_saving + D(".5")) * (sd_payback + D(".005"))
upper = rounded_upper(annuity)
start_upper = rounded_upper(annuity * D("1.03"))
low_npv = D(18230) * (annuity - D("6.8"))
print(f"10-year annuity, 3%: {annuity:.8f}")
print(f"Required covariance: {covariance:,.2f}; maximum magnitude {cap:,.2f}")
print(f"Rounding-permitted NPV upper bound: USD {upper:,.2f}")
print(f"Gap to lower endpoint of reported mean: USD {published-D('.5')-upper:,.2f}")
print(f"Rounding-permitted upper bound with start-of-year deposits: USD {start_upper:,.2f}")
print(f"Illustrative positive floor at the displayed savings/payback extremes: USD {low_npv:,.2f}")
assert abs(covariance) > cap
assert upper < start_upper < published - D(".5")
