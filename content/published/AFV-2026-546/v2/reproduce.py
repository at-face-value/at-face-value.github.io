from decimal import Decimal as D
pre=D('375.85')
for offset in map(D,('25.58','21.58')):
    print(f'Rent deduction NZD {offset:.2f}m gives net fiscal cost NZD {pre-offset:.2f}m')
