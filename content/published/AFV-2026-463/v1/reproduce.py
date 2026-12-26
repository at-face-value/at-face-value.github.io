benefits = 124.13 + 58.74
costs = 140.42
prose = 40.45
print(f'Table net, USD million: {benefits - costs:.2f}')
print(f'Table BCR: {benefits / costs:.5f}')
print(f'Implied BCR with fixed costs: {(costs + prose) / costs:.5f}')
print(f'Implied BCR with fixed benefits: {benefits / (benefits - prose):.5f}')
