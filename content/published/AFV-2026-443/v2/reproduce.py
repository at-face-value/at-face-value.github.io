girls, low, high = 2969.3757, 706.9942, 5231.7572
overall = girls
print(f'Deposited female and pooled point estimates {girls:,.2f}, {overall:,.2f}')
print(f'Deposited limits {low:,.2f}, {high:,.2f}')
deterministic = 46121015.81
threshold = 46200000
print(f'Single cutoffs differ by USD {threshold - deterministic:,.2f}')
print(f'Double cutoffs differ by USD {2 * (threshold - deterministic):,.2f}')
