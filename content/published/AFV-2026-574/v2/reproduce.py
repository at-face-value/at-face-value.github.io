cost, qaly, low, high, change = 2576,.012,-.032,-.008,9.8
print(f'Printed QALY point within printed interval: {low <= qaly <= high}')
print(f'Conditional CNY per QALY on point: {cost/qaly:,.2f}')
print(f'Conditional CNY per percentage point: {cost/change:,.2f}')
print(f'Cited QALY valuation basis: CNY {1.76*72774:,.2f}')
