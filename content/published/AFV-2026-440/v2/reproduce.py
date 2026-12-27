from math import sqrt
base = 129996480.45
investment = 86206803.91
for factor in (1.10, 1.20, 1.30, 1.40, .90, .80, .70, .60):
    one_factor = base - investment * (factor - 1)
    two_factors = base - investment * (factor**2 - 1)
    print(f'{factor:.2f} one-factor MXN {one_factor:,.2f}; squared MXN {two_factors:,.2f}')
print(f'Break-even investment increase: one factor {base / investment:.2%}, squared {sqrt(1 + base / investment) - 1:.2%}')
