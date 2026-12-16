bases = (1667861/602100, 1847347/155928)
results = (6.83, 19.51)
for name, base, good, swapped in zip(("Inpatient", "Day therapy"), bases, results, reversed(results)):
    print(f"{name}: base {base:.6f}, Results {good:.2f} ({100*(good/base-1):+.2f}%), Discussion {swapped:.2f} ({100*(swapped/base-1):+.2f}%)")
assert 6.83 < bases[1] and results[1] > bases[1]
