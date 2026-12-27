reported = 18593
sourced = sum((12795,3094,2504))
print(f'Combined component total: USD {sourced:,}; gap USD {reported-sourced:,}')
for access, cost, visits in zip((283.65,77.75,314.08),(1254,1250,2504),(61,25,104)):
    print(f'Access per visit USD {access/visits:.2f}; delivery per visit USD {cost/visits:.2f}')
