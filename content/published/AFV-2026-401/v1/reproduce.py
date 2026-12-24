valued = .07*41.9
benefit,cost = 27.3,18.8
assert round(valued,1) == 2.9
assert round(benefit-cost,1) == 8.5
print(f"Annual estimate USD {valued:.3f}m; as-printed 2028 discrepancy USD {round(valued,1):.1f}m")
print(f"Base NPV USD {benefit-cost:.1f}m; BCR {benefit/cost:.6f}")
