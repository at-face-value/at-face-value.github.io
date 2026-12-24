factor = sum(1.03**-t for t in range(31))
cost = 9.9
print(f"Expected annual damage difference EURm {8.45-8.37:.3f}, rounding interval {8.445-8.375:.3f} to {8.455-8.365:.3f}")
for annual in (.078,.080,.780):
    benefit = annual*factor
    print(f"Annual EURm {annual:.3f}: PV {benefit:.6f}, NPV {benefit-cost:+.6f}, BCR {benefit/cost:.6f}")
assert round(.078*factor-cost,1) == -8.3 and round(.078*factor/cost,2) == .16
lo = .155*8.25/(1-.155)
hi = .165*8.35/(1-.165)
print(f"Joint display bounds for benefit PV EURm {lo:.6f} to {hi:.6f}, annual {lo/factor:.6f} to {hi/factor:.6f}")
