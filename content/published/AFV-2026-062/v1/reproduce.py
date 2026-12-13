"""Reconstruct the two published RWE scenario 1 cost-saving routes.

Inputs: dos Santos Nunes Nogueira et al. 2026 final article Results 4.4,
Table 7, and publisher-linked Supplementary Material 4, scenario 1.
Python standard library only. No third-party source files required.
"""
from decimal import Decimal as D

pas_cost = D(1013163)
peg_cost = D(1952050)
pas_qaly = D('7.5134')
peg_qaly = D('7.4070')
prose_supp_incremental_cost = D(-1588165)
supp_incremental_nmb = D(1600930)
reference_value = D(120000)

table_cost_difference = pas_cost - peg_cost
qaly_difference = pas_qaly - peg_qaly
saving_gap = abs(prose_supp_incremental_cost - table_cost_difference)
supp_nmb_from_displayed_inputs = reference_value * qaly_difference - prose_supp_incremental_cost
table_nmb_conditional = reference_value * qaly_difference - table_cost_difference

print(f'Table 7 PAS LAR minus PEG cost (R$): {table_cost_difference}')
print(f'Table 7 PAS LAR minus PEG QALYs: {qaly_difference}')
print(f'Results 4.4 / Supplement 4 incremental cost (R$): {prose_supp_incremental_cost}')
print(f'Gap in cost-saving magnitude (R$): {saving_gap}')
print(f'Gap as percent of Table 7 saving: {saving_gap / abs(table_cost_difference) * 100:.2f}%')
print(f'Supplement 4 reported INMB (R$): {supp_incremental_nmb}')
print(f'INMB from rounded supplement inputs (R$): {supp_nmb_from_displayed_inputs}')
print(f'Conditional INMB from Table 7 cost and QALY (R$): {table_nmb_conditional}')
print(f'PEG cost needed for prose saving if PAS Table 7 cost held (R$): {pas_cost - prose_supp_incremental_cost}')

assert table_cost_difference == D(-938887)
assert qaly_difference == D('0.1064')
assert saving_gap == D(649278)
assert abs(supp_nmb_from_displayed_inputs - supp_incremental_nmb) <= D(3)
