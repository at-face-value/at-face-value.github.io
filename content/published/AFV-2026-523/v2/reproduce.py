costs, years = (9926,2326,4394),(796,897,512)
for cost, effect in zip(costs,years):
    print(f'USD per additional couple-year: {cost/effect:.2f}; inverting rounded effect per USD: {1/round(effect/cost,2):.2f}')
print(f'Pooled all arms: USD {sum(costs)/sum(years):.2f}')
print(f'Pooled last two arms: USD {sum(costs[1:])/sum(years[1:]):.2f}')
