from decimal import Decimal as D
values = ('18.83','28.27','9.86','4.82','9.57','11.50','0.44')
total = sum(map(D,values))
print(f'Displayed component sum: USD {total:.2f} million')
print(f'Gap versus displayed total: USD {total-D("63.25"):.2f} million')
