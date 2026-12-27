raw_cost = 19919 - 24842
raw_qaly = .388 - .385
adjusted_cost = 19570 - 25115
adjusted_qaly = .385 - .387
print(f'Raw incremental EUR {raw_cost:,}; QALYs {raw_qaly:.3f}')
print(f'Adjusted incremental EUR {adjusted_cost:,}; QALYs {adjusted_qaly:.3f}')
print(f'Conditional incremental net monetary benefit at EUR160000: {160000 * adjusted_qaly - adjusted_cost:,.2f}')
