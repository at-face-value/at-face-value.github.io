from decimal import Decimal as D
revenue, cost, printed = D('564'),D('156.996'),D('404.004')
print(f'Computed margin {revenue-cost}m som and gap {revenue-cost-printed}m som')
print(f'Separate modeled full-year rentals {4500*140000:,} som')
