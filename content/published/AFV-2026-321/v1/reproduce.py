from decimal import Decimal as D
tariff = D("20.12616")/D("262.50")
model_quantity = D("9.56855")/tariff
assert round(model_quantity, 1) == D("124.8")
energy = D(".06")*D(".0767")
sludge = D(".01")*D("37.64")
published = D(".59566")+D(".05247")+D(".00627")+D("9.56855")
assert published == D("10.22295")
energy_only = published-D("9.56855")+energy
both = energy_only-D(".05247")+sludge
assert energy_only < D(".96970") < both
print(f"Inferred tariff {tariff:.8f}; quantity {model_quantity:.5f} kWh/m3")
print(f"Literal electricity USD {energy}; sludge USD {sludge}")
print(f"Conditional totals per m3: USD {energy_only:.6f} and {both:.6f}")
for volume in (D(".0005"),D(".00005")):
    print(f"0.0624 kWh at {volume} m3: {D('.0624')/volume} kWh/m3")
