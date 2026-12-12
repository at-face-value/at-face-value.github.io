"""AFV-2026-044 v1: exact Table 11 ratios and separate displayed Table 16 BCRs."""
from fractions import Fraction

rows = {
    "AM": {"baseline": (40373, 3427), "scenario 1": (42503, 3905), "scenario 2": (44945, 4428)},
    "PM": {"baseline": (50598, 4171), "scenario 1": (51702, 4311), "scenario 2": (51430, 4373)},
}
for peak, scenarios in rows.items():
    baseline_p, baseline_k = scenarios["baseline"]
    baseline_r = Fraction(baseline_p, baseline_k)
    print(peak)
    for name, (p, k) in scenarios.items():
        ratio = Fraction(p, k)
        change = (ratio / baseline_r - 1) * 100
        print(f"  {name}: {p}/{k} = {float(ratio):.6f} completions/km; change {float(change):+.3f}%")
        if name != "baseline":
            assert ratio < baseline_r
    s2p, s2k = scenarios["scenario 2"]
    print(f"  scenario 2 passenger change: {float((Fraction(s2p, baseline_p)-1)*100):+.3f}%")
    print(f"  scenario 2 km change: {float((Fraction(s2k, baseline_k)-1)*100):+.3f}%")

for name, expected in (("baseline", 7598), ("scenario 1", 8216), ("scenario 2", 8801)):
    assert rows["AM"][name][1] + rows["PM"][name][1] == expected
print("Table 15 combined distance values equal Table 11 AM+PM sums.")

for name, benefit, cost in (("baseline", Fraction(123, 100), Fraction(152, 100)),
                            ("scenario 1", Fraction(238, 100), Fraction(146, 100)),
                            ("scenario 2", Fraction(279, 100), Fraction(143, 100))):
    print(f"Table 16 displayed {name} BCR: {float(benefit/cost):.6f}")
