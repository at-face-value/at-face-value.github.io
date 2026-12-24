"""Reproduce the annual cost, present value and annual equivalent."""
from decimal import Decimal as D

rate = D("1.07")
annual = D(811360)
pv_factor = sum(rate ** -time for time in range(10))
annuity_factor = sum(rate ** -time for time in range(1, 11))
present_value = annual * pv_factor
annual_equivalent = present_value / annuity_factor
net_cost = D(60777104) - D(50324116)
literal_annual_pv = D(6100000) * pv_factor
assert round(present_value) == 6097559
assert round(annual_equivalent) == 868155
assert net_cost == 10452988
print(f"PV factor {pv_factor:.9f}; annualization factor {annuity_factor:.9f}")
print(f"Ten-year cost PV: CAD {present_value:,.2f}")
print(f"Equivalent annual cost: CAD {annual_equivalent:,.2f}")
print(f"Aggregate net monetized cost: CAD {net_cost:,}")
print(f"PV if CAD 6.1m recurred annually: CAD {literal_annual_pv:,.2f}")

