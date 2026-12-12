"""AFV-2026-050: printed per-patient costs and conditional flat-flow comparison.

Inputs are Berrios-Arvey et al. (2026), Tables 2--4, DOI
10.1186/s12962-026-00745-w. Python standard library only.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 28
rows = [(15, 18500), (6, 16000), (3, 14000), (1, 20000)]
table2_per_patient = sum(D(sessions) * D(unit_cost) for sessions, unit_cost in rows)
patients = D(380)
table3_annual_cost = D(92400000)
table3_printed_per_patient = D(243158)
savings_per_patient = D(287000)
initial_investment = D(24773549)
discount_rate = D('0.10')
annuity_factor = sum(D(1) / (D(1) + discount_rate) ** year for year in range(1, 6))

annual_savings = patients * savings_per_patient
table3_net = annual_savings - table3_annual_cost
full_bundle_annual_cost = patients * table2_per_patient
full_bundle_net = annual_savings - full_bundle_annual_cost
table3_flat_npv = -initial_investment + table3_net * annuity_factor
conditional_full_bundle_npv = -initial_investment + full_bundle_net * annuity_factor
printed_table4_values = [D(x) for x in ('-24773549', '15145455', '13768596',
                                      '12516906', '11379915', '10345377')]

assert table2_per_patient == D(435500)
assert abs(table3_annual_cost / patients - table3_printed_per_patient) < D(1)
assert annual_savings == D(109060000)
assert table3_net == D(16660000)
assert sum(printed_table4_values) == D(38382700)

print('Table 2 cost per patient (CLP):', table2_per_patient)
print('Table 3 cost per patient as printed (CLP):', table3_printed_per_patient)
print('Table 3 cost per patient from annual cost (CLP):', round(table3_annual_cost / patients, 3))
print('Per-patient gap, using printed Table 3 value (CLP):', table2_per_patient-table3_printed_per_patient)
print('Annual saving on 380-patient basis (CLP):', annual_savings)
print('Table 3 annual cost and net (CLP):', table3_annual_cost, table3_net)
print('Table 4 displayed discounted values sum (CLP):', sum(printed_table4_values))
print('Flat-flow NPV on Table 3 basis (CLP):', round(table3_flat_npv, 2))
print('Conditional full-bundle annual cost and net (CLP):', full_bundle_annual_cost, full_bundle_net)
print('Conditional full-bundle flat-flow NPV (CLP):', round(conditional_full_bundle_npv, 2))
