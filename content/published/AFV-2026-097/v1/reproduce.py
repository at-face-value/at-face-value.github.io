"""Audit Amode et al., 2025 version of record, Tables 7–8 and 11–14."""
from decimal import Decimal as D
from itertools import accumulate

annual = [7524657,26359065,62366742,105209398,151339081]
cumulative = [7524657,33883722,96250464,201459862,352798943]
current = [15291425699,15658419916,16034221994,16419043322,16813100361]
new = [15283901043,15632060851,15971855252,16313833924,16661761281]
print(f"Five-year sum of annual savings: NGN {sum(annual):,}")
print(f"Fifth-year cumulative savings: NGN {cumulative[-1]:,}")
print(f"Sum of overlapping cumulative balances: NGN {sum(cumulative):,}")
print(f"Difference between past two totals: NGN {sum(cumulative)-sum(annual):,}")
assert list(accumulate(annual)) == cumulative
assert all(abs(first-second-shown)<=1 for first,second,shown in zip(current,new,annual,strict=True))
women = D(2548136)
hsc_cost, oxy_cost = D(51741431419)/women, D(55026681607)/women
hsc_daly, oxy_daly = D(145013)/women, D(176455)/women
print(f"HSC from totals: cost NGN {hsc_cost:,.3f}, DALYs {hsc_daly:.6f} per woman")
print(f"Oxytocin from totals: cost NGN {oxy_cost:,.3f}, DALYs {oxy_daly:.6f} per woman")
print(f"HSC versus comparator: cost change NGN {hsc_cost-oxy_cost:,.3f}, "
      f"DALYs averted {oxy_daly-hsc_daly:.6f}")
assert (round(hsc_cost),round(hsc_daly,3)) == (20306,D("0.057"))  # Table 11 labels oxytocin.
assert (round(oxy_cost),round(oxy_daly,3)) == (21595,D("0.069"))  # Table 11 labels HSC.
