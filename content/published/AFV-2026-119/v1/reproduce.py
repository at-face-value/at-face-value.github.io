from decimal import Decimal as D

# Voigt et al., Table I 42-year rows. The source calls the effects QALYs.
horizon, implant_effect, implant_cost = D(42), D(1770), D(265977)
print(f"Undiscounted per-person upper bound: {horizon} QALYs")
print(f"Illustrative discounted bound, annual 3% and cycles from time zero: "
      f"{sum(D(1)/D('1.03')**n for n in range(42)):.4f} QALYs")
print(f"Implant labelled QALYs / undiscounted upper bound: {implant_effect/horizon:.4f}")
for label, socket_cost, socket_effect in (
    ("Treatment-naive", D(166371), D(1413)),
    ("Treatment-refractory", D(123518), D(1250)),
):
    difference_cost = implant_cost-socket_cost
    difference_effect = implant_effect-socket_effect
    print(f"{label}: cost increment USD {difference_cost:,}, effect increment {difference_effect}")
    print(f"  USD per printed effect unit: {difference_cost/difference_effect:.2f}")
    print(f"  USD per effect unit if the input scale alone is divided by 100: "
          f"{difference_cost/(difference_effect/100):,.2f}")
