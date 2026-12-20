"""Reconstruct the claims from independently transcribed primary-source values."""
from decimal import Decimal as D

def report(label, *values):
    print(label, *(str(v) for v in values), sep=' | ')

def d(s):
    return D(str(s))

for method, cost, icer, probability in [
    ('pooled complete cases', '7.42', 24733, '47.40'),
    ('symptoms, imputed', '9.13', 42322, '23.92'),
    ('symptoms, complete cases', '10.45', 48126, '17.39'),
    ('product requests, imputed', '0.31', 523, '97.32'),
]:
    report(method, icer, probability, d(cost)/icer, d(cost)/icer*25000-d(cost))
report('product requests, complete cases', '-0.71', '93.69')
report('symptom complete-case versus abstract probability, pp', d('17.39')-d('47.40'))
