benefit, net, restricted = 57.2,37.2,9.9
cost = benefit-net
print(f'Implied whole-project cost USD million: {cost:.2f}')
print(f'Break-even cost level {benefit/cost:.2%}; increase {benefit/cost-1:.2%}')
print(f'Whole-project break-even benefit decrease {1-cost/benefit:.2%}')
print(f'Restricted-cost break-even benefit decrease {1-restricted/benefit:.2%}')
