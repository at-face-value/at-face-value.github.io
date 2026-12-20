from decimal import Decimal as D

# Peng et al., abstract, Sensitivity Analyses, and Supplement 1 (eFigures 2, 3).
comparator_cost, comparator_qaly = D(154632), D("14.82")
rows = [
    ("Infliximab", D(152326), D("15.35"), (-15797,-8615), (-9088,10238)),
    ("Adalimumab", D(145419), D("15.55"), (-9088,10238), (-15797,-8615)),
]
for name, cost, qaly, abstract, body in rows:
    ratio = (cost-comparator_cost)/(qaly-comparator_qaly)
    print(f"{name}: base-case ratio from printed totals {ratio:,.2f} USD/QALY")
    print(f"  Abstract range {abstract}; Results range {body}")
    print(f"  Results range includes estimated base case: {body[0] <= ratio <= body[1]}")
    print(f"  Results range crosses zero: {body[0] < 0 < body[1]}")
assert rows[0][3] == rows[1][4] and rows[1][3] == rows[0][4]
