gain = (2.07,2.23,2.07,1.97)
loss = (2.22,3.15,3.02,1.80)
for year, g, l in zip(range(2025,2029),gain,loss):
    print(f'{year} modeled gain less loss: {g-l:+.2f} billion tonne-km')
print(f'2025 through 2028: totals {sum(gain):.2f} gain and {sum(loss):.2f} loss')
