rate = .13
for name,simple, discounted in (("Cycle 1", 1.091, 1.233), ("Cycle 2", 1.804, 2.039)):
    print(f"{name}: simple {simple:.3f}; discounted {discounted:.3f}; "
          f"one-period loading candidate {simple*(1+rate):.5f}")
    print(f"Pass strict two-year screen: simple {simple<=2}, discounted {discounted<=2}")
print(f"Cycle 2 lower rounding bound: {2.039-.0005:.4f} years")
print(f"Minimum days beyond two years: {(2.039-.0005-2)*365.25:.3f}")
assert 2.039-.0005>2
