# Harris et al., equation (1), Table 2 and conclusions. 10.1177/24723444261472571.
for interpretation, r_over_d in (("52% savings", .48), ("53% savings", .47), ("52% of disposable", .52)):
    multiplier = 1/r_over_d
    print(f"{interpretation}: disposable equals {100*multiplier:.2f}% of reusable, or {100*(multiplier-1):.2f}% higher")
print(f"200% higher requires saving {100*(1-1/3):.2f}% relative to disposable.")
assert 1/.47 < 3

groups = ((41, 14), (51, 35), (39, 23), (64, 18), (64, 39), (41, 5))
weighted = sum(saving * count for saving, count in groups)/sum(count for _, count in groups)
print(f"Hospital-count-weighted mean of displayed group percentages {weighted:.2f}%; highest displayed group {max(saving for saving, _ in groups)}%.")
assert max(saving for saving, _ in groups) < 100*(1-1/3)
