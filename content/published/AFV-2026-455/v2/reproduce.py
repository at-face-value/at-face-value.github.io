annual_released = sum((86774, 85526, 97189, 74557))
reported_released = 333413
removed = 27420
print(f'Annual rows released {annual_released:,} tonnes')
print(f'Removed share with annual sum {removed/(annual_released + removed):.2%}')
print(f'Removed share with printed total {removed/(reported_released + removed):.2%}')
print(f'Device use during unit operation {2099/25471:.2%}')
