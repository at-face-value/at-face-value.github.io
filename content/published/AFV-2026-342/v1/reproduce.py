benefit, cost, roi = 8783, 14.1, 629
low, high = (benefit - 0.5) / (cost + 0.05), (benefit + 0.5) / (cost - 0.05)
assert high < roi - 0.5
print(f"Tax ROI from the table: {benefit/cost:.6f}")
print(f"Tax ROI from all permitted rounding: {low:.6f} to {high:.6f}")
print(f"Implied cost at 629 given reported benefit: {benefit/roi:.6f} LBP billion")
print(f"Implied benefit at 629 given reported cost: {cost*roi:.3f} LBP billion")
print(f"Combined-package table ratio: {15243/177:.6f}")
