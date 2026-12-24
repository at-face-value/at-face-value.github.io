weights = (1/3, 2/3)
factors = [weights[0]*1.06**-t+weights[1]*1.12**-t-1.10**-t for t in range(21)]
curvature = max(factors)
endpoint = weights[0]*27.65+weights[1]*9.65
nominal_cost_ceiling = 20+20*.05*20
bound = endpoint+nominal_cost_ceiling*curvature
assert 14.3 < bound < 27.85
print(f"Base discrepancy USDm {27.9-14.3:.2f}")
print(f"Max cost curvature {curvature:.9f}; cash cost ceiling USDm {nominal_cost_ceiling:.2f}")
print(f"Conditional upper bound on 10% NPV USDm {bound:.6f}")
