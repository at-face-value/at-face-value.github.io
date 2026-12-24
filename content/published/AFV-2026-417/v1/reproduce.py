from decimal import Decimal as D
current,unshocked=182264,194400
for factor in (D("0.9"),D("1.1")):
    cost=unshocked*factor
    print(f"Cost {cost:.0f}; vs conventional {cost-current:.0f}; vs unshocked {cost-unshocked:.0f}")
print("Literal stated premium plus further increase:",12137+31577)
