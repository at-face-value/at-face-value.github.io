"""Reproduce the comparator-specific price thresholds in Bonacina et al."""
from decimal import Decimal as D

cohort = 56344
baseline_without = D("3384782.70")
baseline_with = D("3288356.26")
worst_without = D("953051.69")
worst_with = D("2079484.51")
worst_zero_reagent = D("3141681.60")
reagent = D("15.71")
test = D("21.31")
claim = D("4.31")
headroom = worst_zero_reagent - baseline_without
print(f"Worst with PlGF vs baseline without PlGF at zero reagent cost: EUR {headroom:,.2f}")
print(f"At EUR {claim} per pregnancy: EUR {headroom - claim * cohort:,.2f}")
print(f"Equalizing unit price under this comparison: EUR {headroom/cohort:.6f}")
print(f"Absolute value produces EUR {abs(headroom)/cohort:.6f}, a different sign.")
baseline_reduction = (baseline_without - baseline_with) / cohort
print(f"Separate baseline against baseline: test threshold EUR {test-baseline_reduction:.6f}; "
      f"reagent threshold EUR {reagent-baseline_reduction:.6f}")
print(f"Fitting ex-reagent and inclusive worst-case values: EUR "
      f"{(worst_zero_reagent-worst_with)/cohort:.6f} per pregnancy; "
      f"20% higher reagent EUR {reagent*D('1.20'):.6f}")
print(f"Worst against worst: hypothetical actual paid reagent threshold EUR "
      f"{(worst_zero_reagent-worst_without)/cohort:.6f}, conditional on the same other costs")
print(f"Worst against no screening at EUR {claim}: net savings EUR {worst_zero_reagent-claim*cohort:,.2f}")
assert headroom < 0
assert abs((worst_zero_reagent-worst_with) - reagent*D("1.20")*cohort) < D(".02")
