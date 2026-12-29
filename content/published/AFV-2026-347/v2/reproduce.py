ratio = 1.06 / 1.04
events = ((1978, 4780), (2004, 3460), (2011, 3470))
base_implied_cost = 67 - (-11_643) - 11_345
stress_implied_cost = -738 - (-18_426) - 905
low_gross = sum((gross-0.5) * ratio**(2015-year) for year, gross in events)
high_cost = (base_implied_cost + 0.5) * ratio**(2015-1960)
lower_bound = low_gross - high_cost
assert base_implied_cost == 365 and lower_bound > 905
print(f"Implied costs at 4% and 6% JPYbn: {base_implied_cost:,}, {stress_implied_cost:,}")
print(f"6% gross lower bound JPYbn: {low_gross:,.3f}")
print(f"6% cost upper bound JPYbn: {high_cost:,.3f}")
print(f"6% net lower bound JPYbn: {lower_bound:,.3f}")
