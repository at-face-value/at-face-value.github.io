"""Check Chorney et al. time units, AFV-2026-101.

Run: python release_v1.py
Sections 2.1, 2.3, 3.6; Table 10 branch values and economic results.
"""
from decimal import Decimal as D

period = D(30) / D(365)
utilities = tuple(map(D, ("0.95","0.80","0.65","0.50","0.90","0.85","0.80")))
profiles = (
    ("Ambulatory first", "0.932 0.016 0.011 0 0.030 0.011 0", "4716.38", "5008.38"),
    ("Ambulatory comparator", "0.876 0.008 0.022 0.003 0.066 0.020 0.005", "5400.38", "5776.63"),
    ("Observation first", "0.886 0 0.008 0 0.059 0.046 0", "9461.64", "10066.81"),
    ("Observation comparator", "0.863 0.007 0.017 0.003 0.071 0.036 0.003", "9544.14", "10209.06"),
)
print(f"Maximum QALY at full health for 30 days: {period:.8f}")
for label, rates, cost, ratio in profiles:
    p = tuple(map(D, rates.split()))
    weighted = sum(a * b for a,b in zip(p,utilities))
    inferred = D(cost) / D(ratio)
    assert abs(weighted - inferred) < D("0.001")
    print(f"{label}: probability sum {sum(p):.3f}, weighted utility {weighted:.5f}, "
          f"implied utility {inferred:.6f}, 30-day QALY {inferred*period:.6f}, "
          f"conditional US$ {D(ratio)/period:,.2f}/QALY")
for group, icer in (("Ambulatory", D("-100140.63")), ("Observation",D("-16452.70"))):
    print(f"{group} scaled reported incremental ratio US$ {icer/period:,.2f}/QALY")
print(f"US$100,000/QALY corresponds to US$ {D(100000)*period:,.2f} on original utility axis")
