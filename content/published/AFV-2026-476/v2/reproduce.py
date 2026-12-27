for rwf, usd in ((28000, 24.50), (19450, 17)):
    print(f'Implied RWF/USD: {rwf / usd:.2f}; RWF10500 in USD: {10500 / (rwf / usd):.2f}')
print(f'Implied RWF/USD at stated USD8.30: {10500 / 8.30:.2f}')
print(f'Illustrative collected fraction: {28000 / (3 * 10500):.2%}')
