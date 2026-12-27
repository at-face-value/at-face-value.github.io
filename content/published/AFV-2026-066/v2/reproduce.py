from decimal import Decimal as D

# World Bank ICR00634, Annex 6 Tables 6.1, 6.2 and 6.4.
baseline = D('1318274436')
high_npv = D('1397370903')
low_npv = D('1478901982')
high_mitigation = D('379954468')
low_mitigation = D('189977234')

results = {
    'High-SPC NPV increment over baseline': high_npv - baseline,
    'Low-SPC NPV increment over baseline': low_npv - baseline,
    'Low-SPC minus high-SPC NPV': low_npv - high_npv,
    'High-SPC minus low-SPC mitigation value': high_mitigation - low_mitigation,
}
assert results['Low-SPC minus high-SPC NPV'] == D('81531079')
assert high_mitigation > low_mitigation and high_npv < low_npv
for label, value in results.items():
    print(f'{label}: US${value:,}')
print('Table 6.2 EIRR: baseline 17.9%, high 17.9%, low 18.7%')
print('Table 6.2 BCR: baseline 3.66, high 3.66, low 3.76')
print('Table 6.1 appraisal NPV: high US$2,009,374,068 > low US$1,710,363,794')

# P163732, ICR Table 6.3. Base-to-shock NPV differences are one fifth of each stream.
benefit_pv = 460983997 / 0.2
capex_pv = 131100485 / 0.2
operations_pv = 66228625 / 0.2
cost_pv = capex_pv + operations_pv
print(f'Inferred streams, USD: benefits={benefit_pv:.0f}; costs={cost_pv:.0f}; net={benefit_pv-cost_pv:.0f}')
print(f'Implied BCR: {benefit_pv / cost_pv:.6f}; cost implied at printed BCR: {(benefit_pv - cost_pv) / 2.66:.2f}')
