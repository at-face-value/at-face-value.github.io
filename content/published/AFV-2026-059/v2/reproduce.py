"""Displayed Table 6 and Table 8 checks, NZ$ millions, standard library only."""
from decimal import Decimal as D

values = tuple(map(D, ('76', '178', '32', '2405', '389')))
shares = tuple(map(D, ('2.51', '5.86', '1.06', '79.38', '11.19')))
total = D('3030')
cost = D('1473')

print('Table 8 displayed component sum:', sum(values))
print('Table 8 printed total:', total)
print('Component sum minus total:', sum(values) - total)
print('Maximum whole-million rounding difference:', D('3.0'))
print('Residual fifth value if other rows and total stand:', total - sum(values[:4]))
print('Printed fifth share:', shares[4], '%')
print('Share from printed fifth value:', values[4] / total * 100, '%')
print('Share from residual fifth value:', (total-sum(values[:4])) / total * 100, '%')
print('Printed shares sum:', sum(shares), '%')
print('Table 6 benefit less cost:', total - cost)
print('Table 6 benefit/cost:', total / cost)
assert sum(values) - total == D('50')
assert total - cost == D('1557')
assert round(total / cost, 2) == D('2.06')

# Deloitte appendix and Tables 6, 8 and 9.
recurrence = 0.63 * 1 + 0.22 * 3 + 0.15 * 5
family_violence = 2405 + 339
benefits_at_reweighted_recurrence = 3030 - family_violence + family_violence * recurrence / 2.38
print(f'Weighted recurrence: {recurrence:.2f}')
print(f'Conditional benefits NZD million: {benefits_at_reweighted_recurrence:.2f}')
print(f'Conditional BCR: {benefits_at_reweighted_recurrence / 1473:.4f}')
