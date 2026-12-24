from decimal import Decimal as D
a, b, c, published = map(D, ("1.65", "1.07", "11.93", "12.51"))
printed = a + b + c
adjusted = a - b + c
rounding_bound = D("0.005") * 4
assert adjusted == published
assert printed - published > rounding_bound
print(f"Printed and reported total USDm: {printed} and {published}")
print(f"Gap USDm: {printed - published}; rounding bound: {rounding_bound}")
print(f"Total with a negative Component 2 line USDm: {adjusted}")
for label, value in (("Main text", D("5.1")), ("Annex", D("7.1"))):
    print(f"{label} return less the 6% reference, percentage points: {value-6:+}")
