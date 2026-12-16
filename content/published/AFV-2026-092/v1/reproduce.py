from decimal import Decimal as D

# Buendia et al. (2026), Results, six regions described for Figure 3.
groups = (
    ("Dominant", "45.66", True, True),
    ("More cost and QALYs, ICER below WTP", "19.48", True, False),
    ("More cost and QALYs, ICER above WTP", "0.04", False, False),
    ("Dominated", "0.50", False, False),
    ("Lower cost and QALYs, ratio above WTP", "8.84", True, True),
    ("Lower cost and QALYs, ratio below WTP", "25.48", False, True),
)
n=10_000
threshold=5_180
for label,value,preferred,cost_saving in groups:
    percent=D(value)
    print(f"{label:40s} {percent:5.2f}% = {n*percent/100:.0f} runs, "
          f"favorable at USD {threshold:,}: {preferred}; favorable at zero: {cost_saving}")
all_percent = sum(D(p) for _,p,_,_ in groups)
preferred_at_threshold = sum(D(p) for _,p,preferred,_ in groups if preferred)
preferred_at_zero = sum(D(p) for _,p,_,cost_saving in groups if cost_saving)
assert all_percent==D('100.00')
print(f"At USD {threshold:,}: {preferred_at_threshold:.2f}% favorable by published proportions")
print(f"At zero WTP: {preferred_at_zero:.2f}% favorable by published proportions")
print(f"25 out of {n:,} equals {100*D(25)/n:.2f}%; "
      f"replacing printed 0.50% with that count leaves {all_percent-D('.50')+100*D(25)/n:.2f}% classified")
print(f"Base-case incremental net monetary benefit from reported increments: USD {threshold*D('.51')+1038:.2f}")
print(f"Mean PSA incremental net monetary benefit from reported means: USD {threshold*D('.48')+1012:.2f}")
print("Probabilities from the printed regions are separate from the incremental net monetary benefit means.")
