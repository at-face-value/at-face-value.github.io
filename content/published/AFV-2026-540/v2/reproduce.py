from decimal import Decimal as D
base = D(-125079970)+D(25558631)
capital = D(19365470)
for coverage in map(D,('.30','.50','.70')):
    unfunded = capital*(1-coverage)
    print(f'Funding {coverage:.0%}: adding unfunded capital EUR {base+unfunded:,.2f}; subtracting EUR {base-unfunded:,.2f}')
