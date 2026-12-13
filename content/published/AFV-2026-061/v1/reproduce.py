"""Reconstruct the Ibadan PAD/ICR historical appraisal sensitivity row.

All amounts are millions of US dollars, taken from the cited printed tables.
No unpublished model or source file is required. Python standard library only.
"""

from decimal import Decimal as D


def interval(value):
    x = D(value)
    return x - D("0.05"), x + D("0.05")


rows = [
    ("0%", "115.5", "1054.2", "898.8", "6.8"),
    ("5%", "110.3", "495.7", "385.4", "4.5"),
    ("10%", "90.3", "280.5", "190.2", "3.1"),
    ("15%", "79.5", "182.6", "103.0", "2.3"),
]
print("Historical short-term appraisal: PAD Table 6.4 / ICR Annex 4 Table 4")
print("rate, displayed cost, benefit, NPV, BCR; reconstructed NPV and BCR")
for rate, cost, benefit, reported_npv, reported_bcr in rows:
    c, b = D(cost), D(benefit)
    print(rate, cost, benefit, reported_npv, reported_bcr,
          f"NPV={b-c}", f"BCR={b/c:.6f}")

cl, ch = interval("115.5")
bl, bh = interval("1054.2")
reported_npv_interval = interval("898.8")
reported_bcr_interval = interval("6.8")
npv_interval = bl - ch, bh - cl
bcr_interval = bl / ch, bh / cl
print("0% NPV range from rounded displayed inputs:", *npv_interval)
print("0% BCR range from rounded displayed inputs:", *bcr_interval)
print("reported NPV and BCR rounding ranges:", reported_npv_interval,
      reported_bcr_interval)
assert npv_interval[0] > reported_npv_interval[1]
assert bcr_interval[0] > reported_bcr_interval[1]

print("Cost implied by displayed benefit less NPV:", D("1054.2") - D("898.8"))
print("Cost implied by 25%-higher worst-case cost:", D("194.3") / D("1.25"))
print("BCR from benefit and NPV-implied cost:",
      f"{D('1054.2')/(D('1054.2')-D('898.8')):.6f}")
print("Worst-case 0% NPV, BCR:", D("790.7") - D("194.3"),
      f"{D('790.7')/D('194.3'):.6f}")
print("ICR-stage central Table 6 ENPV, BCR:", D("259.10") - D("135.24"),
      f"{D('259.10')/D('135.24'):.6f}")
