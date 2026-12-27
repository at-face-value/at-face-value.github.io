difference = 470333-129243
rate = difference/14
print(f'Raw difference in sample successes: THB {rate:,.2f} per outcome')
print(f'Break-even QALYs per Barthel success at THB 100,000/QALY: {rate/100000:.5f}')
print(f'Crude per-person normalization: THB {(470333/30-129243/28)/(14/30):,.2f} per outcome')
