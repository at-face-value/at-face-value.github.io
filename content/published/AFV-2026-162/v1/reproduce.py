"""Check the pretreated MIRV baseline against published price scenarios."""
from decimal import Decimal as D

baseline = D(188248)
qaly, life_year = D(".53"), D(".79")
qaly_icer, life_year_icer = D(1011310), D(680025)
prices = {D(".70"): D(337286), D(".50"): D(202310), D(".30"): D(67334), D(".10"): D(-67643)}
slope = (prices[D(".70")] - prices[D(".50")]) / D(".20")
extrapolated = prices[D(".70")] + D(".30") * slope
print(f"Literal ratios: USD {baseline/qaly:,.2f}/QALY; USD {baseline/life_year:,.2f}/LY")
print(f"Extrapolated full-price cost: USD {extrapolated:,.2f}")
for fraction, cost in prices.items():
    fitted = extrapolated - (1-fraction)*slope
    print(f"{fraction:.0%} of price: residual USD {cost-fitted:+,.2f}")
    assert abs(cost - fitted) <= 1
implied_qaly = extrapolated / qaly_icer
implied_ly = extrapolated / life_year_icer
print(f"Effects implied by extrapolation and printed ratios: {implied_qaly:.5f} QALY; {implied_ly:.5f} LY")
print(f"Implied net health benefit: {implied_qaly-extrapolated/100000:.3f} QALYs")
assert abs(implied_qaly-qaly) < D(".005")
assert abs(implied_ly-life_year) < D(".005")
