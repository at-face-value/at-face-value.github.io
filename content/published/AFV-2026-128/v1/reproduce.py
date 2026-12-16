"""Reconstruct Table 2 aggregate benefit-cost ratios for World Bank P075941.

December 2025 completion report, economic analysis. NPV in 2013 USD millions.
Python 3 standard library only.
"""
from decimal import Decimal as D
from itertools import product

cases = {
    "Appraisal": (("2.39", "2.12", "1.38"), ("127.8", "103.5", "34.5"), "1.96"),
    "ICR": (("2.13", "1.89", "1.22"), ("65.3", "51.7", "13.0"), "2.27"),
    "ICR with carbon": (("2.64", "2.41", "1.75"), ("95.3", "81.8", "43.2"), "2.27"),
}

def aggregate(ratios, values):
    cost = sum(value / (ratio - 1) for ratio, value in zip(ratios, values))
    return 1 + sum(values) / cost, cost

for scenario, (raw_ratios, raw_values, reported) in cases.items():
    ratios = tuple(map(D, raw_ratios))
    values = tuple(map(D, raw_values))
    actual, cost = aggregate(ratios, values)
    endpoints = [
        aggregate(tuple(value + offset for value, offset in zip(ratios, ratio_offsets)),
                  tuple(value + offset for value, offset in zip(values, npv_offsets)))[0]
        for ratio_offsets in product((D("-.005"), D(".005")), repeat=3)
        for npv_offsets in product((D("-.05"), D(".05")), repeat=3)
    ]
    print(f"{scenario}: country NPV sum {sum(values):.1f}; cost PV {cost:.3f}; "
          f"additive BCR {actual:.4f}; input rounding {min(endpoints):.4f} to "
          f"{max(endpoints):.4f}; printed {reported}")
    if scenario == "ICR":
        implied = sum(values) / (D(reported) - 1)
        print(f"ICR cost PV implied by printed aggregate: {implied:.3f}; gap {cost-implied:.3f}")
        assert max(endpoints) < max(ratios) + D(".005") < D(reported) - D(".005")
    else:
        assert min(endpoints) < D(reported) + D(".005")
        assert max(endpoints) > D(reported) - D(".005")
