annuity = sum(1.02 ** -year for year in range(1, 21))
print(f'Audited EUR per contract: {132.05e6 / 127876:.2f}')
print(f'Annual fiscal break-even earnings in EUR: {1032 / (.45 * annuity):.2f}')
for cost, other_receipts in zip((300, 250, 180), (18500, 23500, 29500)):
    net = 255 - cost
    print(f'Stamp less administration: EUR {net}, conditional total EUR {net + other_receipts}')
print(f'Original optimistic arithmetic: EUR {600 - 180 + 29500}')
