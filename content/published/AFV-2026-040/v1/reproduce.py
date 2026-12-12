"""Exact arithmetic from DWP Connect to Work PBC2 summary Tables 1, 2, 6, 7."""

tables = {
    "Table 1 SCBA, funded": (483, 1428, 1912),
    "Table 1 SCBA, total": (767, 2267, 3034),
    "Table 2 old model, funded": (386, 1061, 1447),
    "Table 2 old model, total": (600, 1649, 2249),
    "Table 6 central, funded": (428, 1266, 1694),
    "Table 6 central, total": (729, 2140, 2864),
    "Table 7 low": (310, 917, 1227),
    "Table 7 central": (724, 2140, 2864),
    "Table 7 high": (1034, 3447, 4091),
}

for label, (ame, social, roi) in tables.items():
    total = ame + social
    gap = total - roi
    print(f"{label}: AME {ame} + social {social} = {total}; printed ROI {roi}; gap {gap} (GBP million)")

assert tables["Table 7 high"][0] + tables["Table 7 high"][1] - tables["Table 7 high"][2] == 390
assert tables["Table 6 central, total"][0] + tables["Table 6 central, total"][1] - tables["Table 6 central, total"][2] == 5
print("Table 7 high social implied if printed ROI and AME are retained: 4091 - 1034 = 3057 (GBP million)")
print("Table 7 high AME implied if printed ROI and social are retained: 4091 - 3447 = 644 (GBP million)")
print(f"High column gap / printed ROI: {390/4091:.2%}; gap / component sum: {390/4481:.2%}")
