spending = 332
other_value = 80.9
circulation = 220
for multiplier in (1, 1.7):
    total = spending + other_value + multiplier * circulation
    print(f'Modeled EUR millions: {total:.1f}, ratio: {total / spending:.3f}')
