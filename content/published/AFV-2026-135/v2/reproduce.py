"""Check the annual home-dialysis weighted cost in Hill et al. (2025).

doi:10.1007/s40258-025-00976-7, Table 3 and Supplementary Text S2.
Python 3 standard library only. Currency GBP per patient-year.
"""
from decimal import Decimal as D

pd_cost, hhd_cost = D(44414), D(57641)
pd_weight, hhd_weight = D(".737"), D(".262")
published_main, published_supp = D(47894), D(42477)
literal = pd_cost * pd_weight + hhd_cost * hhd_weight
normalized = literal / (pd_weight + hhd_weight)
complement = pd_cost * pd_weight + hhd_cost * (1 - pd_weight)
print(f"Unnormalised printed shares: GBP {literal:,.2f}")
print(f"Normalised printed shares: GBP {normalized:,.2f}")
print(f"Complement of printed 73.7% share: GBP {complement:,.2f}")
print(f"Main less supplementary result: GBP {published_main-published_supp:,.0f}")
print(f"Routine and hospital-related cost components: home HD GBP {24543+33098:,}, "
      f"in-centre HD GBP {37759+33098:,}")
assert published_supp < pd_cost < normalized < hhd_cost

# Hill et al., Supplementary Table S3, matched treatment costs.
delta_cost, delta_qaly, wtp = 18458, .345, 20000
print(f"Equal-cost scenario incremental NMB at £{wtp}: £{wtp*delta_qaly-delta_cost:,.2f}")
print(f"Equal-cost scenario ICER: £{delta_cost/delta_qaly:,.2f}/QALY")
