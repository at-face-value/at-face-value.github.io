"""Reproduce the Bonymaen House scenario ratios and bed adjustment."""
from decimal import Decimal as D

rif, full = D(639000), D(1556400)
upper = sum(map(D, ("945208.50", "103779.90", "456.48", "910350")))
gross_low = D(145600)/(D(".65")*D(".4")*D(".4"))
gross_high = D(910350)/(D(".9")*D(".85")*D(".85"))
assert gross_low == gross_high == D(1400000)
base = D("1790566.18")
bed = gross_low * D(".80") * D(".55") * D(".55")
corrected = base - gross_low + bed
assert round(upper/rif, 2) == D("3.07") and corrected == D("729366.18")
assert base > full > corrected > rif
print(f"Upper total GBP {upper:,.2f}; RIF ratio {upper/rif:.6f}, full cost {upper/full:.6f}")
print(f"Upper bed alone / RIF: {D(910350)/rif:.6f}; implied numerator at 1.44: {D('1.44')*rif:,.2f}")
print(f"Implied gross bed GBP {gross_low:,.2f}; adjusted base bed GBP {bed:,.2f}")
print(f"Adjusted total GBP {corrected:,.2f}; RIF ratios {base/rif:.4f}, {corrected/rif:.4f}")
print(f"Full-cost ratios {base/full:.4f}, {corrected/full:.4f}")

