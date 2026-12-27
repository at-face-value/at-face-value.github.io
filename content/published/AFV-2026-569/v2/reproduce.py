capital_mad, capital_usd = 8_100_000,812_000
saving_mad, saving_usd = 6_500_000,6_519_000
rate = capital_mad/capital_usd
print(f'Investment implied MAD/USD {rate:.3f}')
print(f'Savings implied MAD/USD {saving_mad/saving_usd:.3f}')
print(f'At the investment rate, conditional savings equivalent USD {saving_mad/rate:,.2f}')
