"""Verify the Table 3 standard-therapy bound from the published inputs.

Villamañan et al. (2026), doi:10.1007/s41669-026-00667-6.
Table 1, supplement Table A2, sections 2.2, 2.3.3 and 2.5, Table 3.
Python 3 standard library only. Currency EUR per patient.
"""
from decimal import Decimal as D

low, high = D("327.33"), D("633.41")
discount_rate = D("0.03")
mixed = low * D("0.354") + high * D("0.646")
perpetuity = high * (1 + discount_rate) / discount_rate
finite = sum(high / (1 + discount_rate) ** year for year in range(60))
print(f"Annual mixed cost: EUR {mixed:,.5f}")
print(f"60-year start-paid maximum: EUR {finite:,.2f}")
print(f"Start-paid perpetual maximum: EUR {perpetuity:,.2f}")
for arm, published in (("Tezepelumab", D("85564.39")), ("Omalizumab", D("78835.21"))):
    print(f"{arm}: EUR {published:,.2f}, {published/perpetuity:.3f} times perpetual maximum")
    assert published > perpetuity > finite
