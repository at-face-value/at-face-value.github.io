"""AFV-2026-065 v1: arithmetic from Slob et al. 2026 Table 3.

EUR, five-year budget totals. No model or source-file dependency.
"""
from decimal import Decimal as D

rows = [
    ('T2DM very high CVD risk, excluding HF/CKD', 982477088, 967428307, D('1.56')),
    ('HF regardless of T2DM', 3401463969, 2902546925, D('17.19')),
    ('CKD regardless of T2DM', 14327263258, 13290310259, D('7.80')),
    ('Total', 18711204315, 17160285491, D('9.04')),
]

print('Slob et al. 2026, Table 3; five-year EUR costs')
print('row | current | optimized | saving | printed % | saving/current % | saving/optimized %')
for name, current, optimized, reported in rows:
    saving = D(current - optimized)
    pct_current = (saving / D(current) * 100).quantize(D('.01'))
    pct_optimized = (saving / D(optimized) * 100).quantize(D('.01'))
    print(f'{name} | {current} | {optimized} | {saving} | {reported} | {pct_current} | {pct_optimized}')
    assert pct_optimized == reported

assert sum(D(current-optimized) for _,current,optimized,_ in rows[:-1]) == D(1550918824)
assert D(rows[-1][1]-rows[-1][2]) == D(1550918824)
print('Absolute net saving and row sum: EUR 1,550,918,824, unchanged by percentage denominator.')
