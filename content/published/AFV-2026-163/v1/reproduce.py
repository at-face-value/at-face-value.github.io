"""Reconstruct the published ED counterfactual survey share and diversion scale."""
from decimal import Decimal as D

n = D(74103)
ed = D(14272)
other_counts = sum((26994, 18334, 8773, 2426))
rate = ed / n
visits = D(101416)
effective = visits - 548
published_rate = D(".24")
print(f"Reported ED counts / survey total: {rate:.4%}")
print(f"Missing count across printed categories: {n-ed-other_counts:,.0f}")
print(f"ED count implied by exhausting categories: {n-other_counts:,.0f} ({(n-other_counts)/n:.4%})")
for count in (visits, effective):
    print(f"{count:,.0f} visits: {rate*count:,.0f} at printed count share; "
          f"{published_rate*count:,.0f} at the deterministic 24%")
print(f"Share implied by reported 24,385 diversions at overall volume: {D(24385)/visits:.4%}")
assert not D(".235") <= rate < D(".245")
assert D(".235") <= (n-other_counts)/n < D(".245")
