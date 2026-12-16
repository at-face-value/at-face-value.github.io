"""Luckham et al. public list-price NMB and ranking."""
values = {"Bevacizumab": (9308, 9.211, 174916),
          "Subthreshold micropulse laser": (4458, 8.944, 174414),
          "Standard threshold laser": (4919, 8.928, 173646)}
wtp = 20000
ranked = sorted(values, key=lambda name: values[name][2], reverse=True)
for rank, name in enumerate(ranked, 1):
    cost, qaly, nmb = values[name]
    print(f"{rank} {name}: published {nmb}, reconstructed from rounded inputs {wtp*qaly-cost:.2f}")
a, b = (values[name] for name in ranked[:2])
print(f"Published first-place margin: GBP {a[2]-b[2]:.2f}")
print(f"Minimum gap when both published NMBs are rounded pounds: GBP {a[2]-b[2]-1:.2f}")
print(f"Published rank margin as proportion of lower NMB: {(a[2]-b[2])/b[2]:.6%}")
print(f"Pairwise slope using rounded absolute cost and QALY: GBP {(a[0]-b[0])/(a[1]-b[1]):.2f}/QALY")
