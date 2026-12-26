other, flood, cost = 29.03, 42.64, 41.73
print(f'Net USD millions: {other + flood - cost:.2f}')
print(f'Conservative base BCR: {(other + flood) / cost:.4f}')
print(f'Conditional sequential BCR: {(other + flood * .65 / .8) / cost:.4f}')
print(f'Conditional break-even damage reduction: {(.8 * (cost - other) / flood):.2%}')
