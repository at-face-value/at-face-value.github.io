"""IFAD GREEN project design Annex 4 Table 10 hurdle and static PV checks."""
hurdle = .089
cases = [
    ("Base", .41, 1.26, 843, 70_845, 1, 1),
    ("Cost +10%", .26, 1.15, 525, 44_088, 1, 1.1),
    ("Cost +20%", .11, 1.05, 206, 17_330, 1, 1.2),
    ("Benefits -10%", .25, 1.14, 440, 37_003, .9, 1),
    ("Benefits -20%", .03, 1.01, 38, 3_161, .8, 1),
    ("Joint adverse", .08, 1.03, 122, 10_246, .9, 1.1),
    ("One-year delay", .16, 1.22, 713, 59_918, None, None),
]
base = cases[0][4]
costs = (base - cases[1][4]) / .1
benefits = (base - cases[3][4]) / .1
print(f"Reconstructed base PVs from 10% scenario deltas, BDT million: B={benefits:.1f}, C={costs:.1f}")
for label, irr, ratio, usd_npv, bdt_npv, b_scale, c_scale in cases:
    print(f"{label}: EIRR {irr:.0%}, margin {(irr-hurdle)*100:+.1f} points; BCR {ratio:.2f}; NPV USD {usd_npv}m")
    if b_scale is not None:
        print(f"  static implied BCR {benefits*b_scale/(costs*c_scale):.5f}; NPV BDT {benefits*b_scale-costs*c_scale:.1f}m; printed {bdt_npv}m")

# Illustration only: repeated sign changes allow positive NPV above one IRR.
first, second = (1/1.03, 1/1.20)
def example_npv(rate):
    factor = 1 / (1 + rate)
    return -(factor - first) * (factor - second)
for rate in (.03, hurdle, .20):
    print(f"Multiple-root example at {rate:.1%}: NPV {example_npv(rate):+.8f}")
