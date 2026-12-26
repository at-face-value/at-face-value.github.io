"""Reproduce AFV's audit of Welsh Government GSR 112/2026 (English edition).
Source inputs: executive summary, sections 2.5.1, 2.8, 3.3 and 3.5,
and Tables 3.3–3.5. Run with Python 3, standard library only.
"""
from decimal import Decimal as D

fund, full_cost = D("639000"), D("1556400")  # section 2.5.1, 2024/25
published_total, published_beds = D("1790566.18"), D("1400000")  # Table 3.3
other = published_total - published_beds
lower_gross = D("145600") / (D(".65") * D(".40") * D(".40"))
upper_gross = D("910350") / (D(".90") * D(".85") * D(".85"))
assert lower_gross == upper_gross == published_beds

# Conditional application of the sensitivity tables' convention to Table 3.3.
retention = D(".80") * D(".55") * D(".55")
conditional_beds = published_beds * retention
conditional_total = other + conditional_beds
assert retention == D(".242") and conditional_beds == D("338800")
assert conditional_total == D("729366.18")

upper_total = sum(map(D, ("945208.50", "103779.90", "456.48", "910350.00")))
assert upper_total == D("1959794.88") and round(upper_total / fund, 2) == D("3.07")
print(f"Upper table total GBP {upper_total:,.2f}; RIF ratio {upper_total/fund:.6f}")
print(f"Upper full delivery ratio {upper_total/full_cost:.6f}")
print(f"Upper bed alone / RIF {D('910350')/fund:.6f}; numerator implied by 1.44 GBP {D('1.44')*fund:,.2f}")
print(f"Gross beds recovered independently GBP {lower_gross:,.2f} and {upper_gross:,.2f}")
print(f"Published beds GBP {published_beds:,.2f}; other benefits held fixed GBP {other:,.2f}")
print(f"Conditional beds GBP {conditional_beds:,.2f}; modelled retention {retention:.1%}")
print(f"Published and conditional total social value GBP {published_total:,.2f}, {conditional_total:,.2f}")
for name, cost in (("Full service delivery", full_cost), ("RIF contribution", fund)):
    required = cost - other
    print(f"{name}: cost GBP {cost:,.2f}; bed break-even GBP {required:,.2f} ({required/published_beds:.1%} of published beds)")
    print(f"  BCR using published benefits {published_total/cost:.6f}; conditional BCR {conditional_total/cost:.6f}")
    print(f"  Published-benefit margin GBP {published_total-cost:+,.2f}; conditional margin GBP {conditional_total-cost:+,.2f}")
assert full_cost - other == D("1165833.82") and fund - other == D("248433.82")
assert published_total > full_cost > conditional_total > fund
assert round(published_total/full_cost, 2) == D("1.15")
assert round(conditional_total/full_cost, 2) == D(".47")
print("The thresholds are conditional arithmetic. The report does not identify incremental bed-days or cash savings.")
