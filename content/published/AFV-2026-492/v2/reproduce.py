effect = 14.17 / 25.74
for description, cost in (('Active',13631),('Inclusive',20213)):
    print(f'{description} INR per 0.1 descriptive SD: {cost * .1 / effect:.2f}')
print(f'Conditional USD at INR73.90 per dollar: {20213 / 73.90:.2f}')
