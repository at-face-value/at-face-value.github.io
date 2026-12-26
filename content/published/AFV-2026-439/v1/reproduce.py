for year, values, own, other in ((2023, [109, 106, 57, 211], 483, 638), (2024, [159, 145, 77, 257], 638, 483)):
    print(year, 'own-year shares', [round(100 * value / own, 2) for value in values])
    print(year, 'crossed shares', [round(100 * value / other, 2) for value in values])
print('Largest objective expenditure increase EUR million:', 257 - 211)
