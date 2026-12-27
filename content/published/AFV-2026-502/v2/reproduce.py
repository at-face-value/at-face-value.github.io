cost = 563985
narrow = 143498 + 162777
savings = 317610 + 58680
print(f'Modeled recruiting cost savings: AUD {savings:,}')
print(f'Share of total cost: {savings/cost:.2%}; shortfall AUD {cost-savings:,}')
print(f'Share of management and tuition outlay: {savings/narrow:.2%}')
