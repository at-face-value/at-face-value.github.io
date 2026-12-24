"""Reproduce the veteran rapid re-housing denominator sensitivity."""
from decimal import Decimal as D

all_households, rrh_households = D(68834), D(44919)
demand, annual_rate, price = D(69679), D(".641"), D(8486)
reported_reopened, narrative_reopened, gap = D(9566), D(44106), D(25555)
assert round(100 * narrative_reopened/all_households, 1) == D("64.1")
assert round(100 * (demand-gap)/all_households, 1) == D("64.1")
assert round(100 * reported_reopened/all_households, 2) == D("13.90")
hud_residual = D(104066) + D(43262) - D(90741) - D(41663)
assert hud_residual == 14924
assert round(100 * reported_reopened/hud_residual, 1) == D("64.1")
large_gap = (demand - all_households * annual_rate) * price
narrow_gap = (demand - rrh_households * annual_rate) * price
assert 0 < large_gap < narrow_gap
print(f"Table 2 implied reopenings: {demand-gap}; Table 1 rate from its disclosed stock and reopenings: {100*reported_reopened/all_households:.4f}%")
print(f"Reopenings at fixed 64.1%: {all_households*annual_rate:.3f} or {rrh_households*annual_rate:.3f}")
print(f"Annual gap conditional on unit rate and price: USD {large_gap:,.2f} or {narrow_gap:,.2f}")
print(f"Difference: USD {narrow_gap-large_gap:,.2f}")


