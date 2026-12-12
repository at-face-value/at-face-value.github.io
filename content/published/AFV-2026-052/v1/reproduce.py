"""AFV-2026-052: displayed POPP cost/value arithmetic; Python stdlib only.

Inputs are LGA (2024), Table one and POPP annex, and Windle et al. (2009)
for the £1.20 saving estimate and £0.80--£1.60 range. GBP millions.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 20
table_cost = D(393)
table_value = D(471)
annex_cost = D('392.5')
annex_value = D('863.4')

table_ratio = table_value / table_cost
annex_ratio = annex_value / annex_cost
annex_value_less_cost = annex_value - annex_cost
rounding_upper_ratio = D('471.5') / D('392.5')
table_surplus = table_value - table_cost
double_cost_gap = 2 * table_cost - table_value
aggregate_ratio = D('11100') / D('3500')

assert annex_value_less_cost == D('470.9')
assert annex_value_less_cost.quantize(D(1)) == table_value
assert table_ratio < 2 and rounding_upper_ratio < 2

print('Table one value/cost:', round(table_ratio, 6))
print('Table one surplus (GBP million):', table_surplus)
print('Largest ratio under nearest-million rounding:', round(rounding_upper_ratio, 6))
print('Gap to twofold value at printed Table one cost (GBP million):', double_cost_gap)
print('Annex total value/cost:', round(annex_ratio, 6))
print('Annex value less cost (GBP million):', annex_value_less_cost)
print('Annex value minus Table one value (GBP million):', annex_value-table_value)
print('Aggregate displayed value/cost:', round(aggregate_ratio, 6))
print('Aggregate displayed surplus (GBP million):', D('11100')-D('3500'))
