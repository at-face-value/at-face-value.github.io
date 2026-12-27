ben, value, spending = 91.8255,85.058,19.6
print(f'Modeled mortality value share: {value/ben:.2%}')
print(f'Ratio on displayed amounts: {ben/spending:.3f}')
print(f'Conditional ratio excluding mortality valuation: {(ben-value)/spending:.3f}')
