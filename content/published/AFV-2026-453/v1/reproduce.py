sealed, retained, filled = 63242, 50532, 1063
tariff = 882.65
cost = sealed * 594.9 + filled * tariff
model_value = retained * tariff
print(f'Displayed component costs RUB {cost:,.2f}')
print(f'Net under one-filling assumption RUB {model_value - cost:,.2f}')
print(f'Break-even fillings {cost/tariff:,.2f} ({cost/tariff/sealed:.2%} of sealed teeth)')
