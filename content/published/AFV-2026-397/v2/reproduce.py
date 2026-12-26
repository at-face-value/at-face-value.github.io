year = 25
general, health = .035,.015
high = (1+general)**-year
low = (1+health)**-year
assert abs(low/high-1.62876) < .00001
print(f"Year-{year} PV per unit at general and health rates {high:.6f} and {low:.6f}")
print(f"Lower to higher rate PV ratio {low/high:.6f}")
