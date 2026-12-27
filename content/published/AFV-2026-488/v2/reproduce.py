standard, factor = 1.21, 2
gross = 1260 * 43.30
print(f'Expanded percentage from displayed inputs: {standard * factor:.2f}')
print(f'Implicit standard percentage at reported expanded 3.6: {3.6 / factor:.2f}')
print(f'Gross EUR {gross:.2f}; payback years {95000 / gross:.3f}; including maintenance {95000 / (gross - 1425):.3f}')
