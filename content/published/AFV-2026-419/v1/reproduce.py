def components(npv,ratio):
    cost=npv/(ratio-1)
    return cost,cost*ratio
close=components(47.7,1.92)
for appraisal in (57.49,57.89):
    estimates=components(appraisal,1.75)
    print(appraisal,*(round(100*(1-after/before),3) for after,before in zip(close,estimates)))
print(f"NPV gap: {57.89-57.49:.2f}m")
