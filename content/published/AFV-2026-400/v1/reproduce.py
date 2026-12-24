def annuity(n, rate):
    return sum((1+rate)**-year for year in range(1,n+1))
benefit,cost = 332.5,121.4
share = annuity(15,.03)/annuity(25,.03)
assert round(benefit/cost,2) == 2.74
print(f"Detailed BCR {benefit/cost:.6f}; shorter level-flow share {share:.6f}")
print(f"Illustrative benefit USD {benefit*share:.3f}m, NPV USD {benefit*share-cost:.3f}m, BCR {benefit*share/cost:.6f}")
