values = (7648, 9993, 9343, 10850, 10850)
print(f'Sum of five gross figures: {sum(values):,} TJ')
print(f'Average of gross figures: {sum(values)/len(values)/1000:.4f} PJ/year')
for net in (12795,33460):
    print(f'Separate net estimate averaged over the display: {net/5/1000:.3f} PJ/year')
