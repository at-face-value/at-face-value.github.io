cost = sum((2485050, 187500, 1848000, 9362820, 6171865))
assert cost == 20055235
print(f"Table 3 total {cost:,}; per 17,494 hours {cost/17494:.4f}; per 12,086 hours {cost/12086:.4f}; abstract 1720 implies denominator {cost/1720:.4f} or cost {1720*12086:,}")
for case, patients, unit_value in (("worst", 3310, 5500), ("base", 9281, 12500)):
    benefit = patients * unit_value
    print(f"{case}: benefit EUR {benefit:,}; one-month net ROI {100*(benefit/cost-1):.4f}%; break-even {30*cost/benefit:.4f} days (30-day month), {31*cost/benefit:.4f} (31-day month)")
assert 30 * cost/(3310*5500) > 31
