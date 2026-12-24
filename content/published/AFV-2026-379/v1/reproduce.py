from decimal import Decimal as D
gross, investment = map(D, ("5249076.49","1559073.95"))
flows = list(map(D, ("3109823.83","1682612.59","398897.21","49268.34","8474.51","0")))
net = gross-investment
assert net == D("3690002.54") and gross-sum(flows) == D(".01")
pv = sum(v/D("1.031")**year for year,v in enumerate(flows))
print(f"Published basis EUR gross {gross:,.2f}; net {net:,.2f}; ratio {gross/investment:.6f}")
print(f"Ratio if prose amount were net {(gross+investment)/investment:.6f}")
print(f"Displayed annual undiscounted sum EUR {sum(flows):,.2f}")
print(f"Conditional discounted gross EUR {pv:,.2f}; net {pv-investment:,.2f}; ratio {pv/investment:.6f}")
