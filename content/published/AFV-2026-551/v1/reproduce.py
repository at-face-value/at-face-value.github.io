from decimal import Decimal as D
gross = D('607.7')+D('538.2')
net = D('598.7')
cost = gross-net
print(f'Option 2 gross benefit GBP {gross}m, implied gross cost GBP {cost}m')
print(f'BCR on the same base: {gross/cost:.4f}')
print(f'NPSV needed for 2.15 at unchanged gross benefit, GBP {gross-gross/D("2.15"):.1f}m')
