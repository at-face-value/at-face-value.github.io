from decimal import Decimal as D
for name, benefit, cost, shown, detailed in (
    ("Alvarado 12%", "9.35", "9.26", ".05", ".094"),
    ("Pirane 4%", "70.37", "28.23", "42.12", "42.139"),
):
    ben, cst, printed, check = map(D, (benefit,cost,shown,detailed))
    inferred = ben-cst
    assert abs(printed-inferred) > D(".015")
    print(f"{name}: implied NPV USDm {inferred}; published {printed}; detailed {check}; gap {inferred-printed:+}")
print(f"Alvarado 6% detailed BCR {16110/9886:.6f}; reported headline 1.9")
print(f"Alvarado 12% detailed BCR {9354/9260:.6f}")
