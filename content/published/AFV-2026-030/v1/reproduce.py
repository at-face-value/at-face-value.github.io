from fractions import Fraction

# Yehoshua et al. 2026, final publisher article, Tables 3-5.
# Costs are incremental US dollars, vaccination minus no vaccination.
base = {
    'FDA combined': (3858077769, -2146785914, 1711291854, 251630, 6807),
    'FDA 18-64 high risk': (2398355132, -1254939211, 1143415922, 70493, 16238),
    'FDA 65+': (1459722636, -891846703, 567875933, 181137, 3137),
}
for group, (direct, indirect, reported_total, qalys, reported_icer) in base.items():
    component_sum = direct + indirect
    assert abs(component_sum - reported_total) <= 1, (group, component_sum, reported_total)
    assert reported_total > 0 and qalys > 0
    print(f'{group}: direct={direct:+,}; indirect={indirect:+,}; '
          f'total={reported_total:+,}; QALYs={qalys:+,}; '
          f'printed societal ICER=${reported_icer:,}/QALY; '
          f'displayed-cell ratio=${float(Fraction(reported_total, qalys)):,.2f}/QALY')
print('Table 4 ACIP all adults 18+: societal cost=+2,214,075,137; printed ICER=$8,008/QALY')
print('Table 5 hypothetical 1-million-member plan, 65+: societal net cost=-5,754 (separate BIA)')
