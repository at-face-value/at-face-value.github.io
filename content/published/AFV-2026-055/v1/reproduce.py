"""AFV-2026-055 final-article NMB and exchange calculations; stdlib only.

Inputs: Purohit et al. (2026), DOI 10.1111/add.70469, abstract, Methods,
Results, Tables 3--4. Trillion INR/USD units unless stated otherwise.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 28
qalys_million = D('71.16')
inr_per_qaly = D(171498)
incremental_direct_cost_billion = D(3404)
indirect_cost_avoided_billion = D(6914)
inr_per_usd = D('78.60')
abstract_inr_trillion = D('8.21')
abstract_usd_trillion = D('1.03')

monetized_qalys_trillion = qalys_million * inr_per_qaly / D(10**6)
abridged_nmb_trillion = monetized_qalys_trillion - incremental_direct_cost_billion / D(1000)
full_nmb_trillion = abridged_nmb_trillion + indirect_cost_avoided_billion / D(1000)
low = D('71.155') * inr_per_qaly / D(10**6) - D('3404.5') / D(1000)
high = D('71.165') * inr_per_qaly / D(10**6) - D('3403.5') / D(1000)

assert abridged_nmb_trillion.quantize(D('.01')) == D('8.80')
assert full_nmb_trillion.quantize(D('.01')) == D('15.71')
assert low > abstract_inr_trillion

print('Monetized QALYs (INR trillion):', monetized_qalys_trillion)
print('Abridged NMB (INR trillion):', abridged_nmb_trillion)
print('Displayed-input rounding envelope (INR trillion):', low, high)
print('Full-societal NMB (INR trillion):', full_nmb_trillion)
print('Abstract INR 8.21 trillion converted to USD trillion:', abstract_inr_trillion/inr_per_usd)
print('Results INR 8.80 trillion converted to USD trillion:', D('8.80')/inr_per_usd)
print('Abstract USD 1.03 trillion implies INR trillion:', abstract_usd_trillion*inr_per_usd)
