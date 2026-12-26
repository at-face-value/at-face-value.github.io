"""Compare the displayed Table 7 uptake scenarios with the same usual-care cohort."""
baseline = 199_853_531
rapid = 159_882_825 + 52_474_878
slow = 206_105_617
assert rapid == 212_357_703
for label, gross in (("Rapid", rapid), ("Slow", slow)):
    print(f"{label}: gross R{gross:,}, baseline R{baseline:,}, incremental R{gross-baseline:,}")
assert rapid - baseline == 12_504_172
assert slow - baseline == 6_252_086
