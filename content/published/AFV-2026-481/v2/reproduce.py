benefit, cost, rate = 363.29, 190, .05
for label, years in (('41 payments from time zero', range(0, 41)), ('40 payments from year one', range(1, 41)), ('40 payments from year six', range(6, 46))):
    pv = sum(benefit / (1 + rate) ** year for year in years)
    print(f'{label}: USD present value {pv:.2f}, BCR {pv / cost:.2f}')
