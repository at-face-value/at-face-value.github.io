cost, children, cases = 378674.21, 22853, 260
modeled_daly = cases * 68.5 * .09
print(f'PPP USD per detected case: {cost/cases:,.2f}')
print(f'Modeled DALYs per 100 children: {100*modeled_daly/children:.4f}')
print(f'PPP USD per modeled DALY: {cost/modeled_daly:.2f}')
