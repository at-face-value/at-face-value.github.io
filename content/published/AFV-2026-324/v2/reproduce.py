from decimal import Decimal as D
abstract_cost = D("231.98")-D("131.79")
abstract_effect = D("101.53")-D("85.9")
for label, cost, effect in (
    ("Abstract",abstract_cost,abstract_effect), ("Deterministic",D("334.1"),D("46.4")),
    ("Probabilistic",D("331.7"),D("156.4")),
):
    ratio = cost/effect
    assert ratio < 25 and ratio < 150
    print(f"{label}: USD {cost}, DALYs averted {effect}; USD {ratio:.6f} per DALY")
lower = (abstract_cost-D(".01"))/(abstract_effect+D(".055"))
upper = (abstract_cost+D(".01"))/(abstract_effect-D(".055"))
assert lower > D("2.12")
print(f"Abstract operand rounding bounds: {lower:.6f} to {upper:.6f}")
