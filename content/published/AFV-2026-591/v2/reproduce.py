from decimal import Decimal as D
ratios = [790,2073,2260,1780]
effects = list(map(D, [".373",".142",".130",".166"]))
for price, effect in zip(ratios, effects):
    print(f"Figure ratio Int$ {price:,}; matched effect {effect}: implied cost Int$ {price*effect:.2f}")
print(f"12-week drug scenario from daily rate: Int$ {D(60)*84/D('17.09'):.2f}")
