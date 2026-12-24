from decimal import Decimal as D
def ratio(effect, cost):
    return 100*D(effect)/D(cost)
for effect in (".12",".121",".167",".17"):
    print(f"Effect {effect}: {ratio(effect,19):.6f} SD per USD 100")
lower = ratio(".1205","19.5")
upper = ratio(".1215","18.5")
assert lower < ratio(".121",19) < upper < D(".89")
print(f"Average effect rounding range: {lower:.6f} to {upper:.6f}")
print(f"Implied cost to yield 0.89: USD {100*D('.121')/D('.89'):.4f}")
