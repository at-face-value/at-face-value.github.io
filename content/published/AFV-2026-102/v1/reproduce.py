"""Verify same-draw percentile and probability bounds, AFV-2026-102.

Run: python release_v1.py
Birne et al. (2026), Table 2.
"""
from decimal import Decimal as D
from math import ceil

draws = 20000
level = D("0.025")
reported = D("0.96")
for label, lower, threshold in (('BCR', D('2.04'), D(1)), ('NPV', D(14008), D(0))):
    assert lower > threshold
    max_unfavorable = ceil(draws * level)  # conservative bound for usual rank/interpolation conventions
    exact_unfavorable = int(draws * (1 - reported))
    min_if_rounded = ceil(draws * (1 - D("0.965")))
    assert min_if_rounded > max_unfavorable
    print(f"{label}: threshold {threshold}, 2.5th percentile {lower}; at most about "
          f"{max_unfavorable} of {draws:,} draws can be unfavorable "
          f"(favorable >= {D(1) - D(max_unfavorable)/draws:.1%}).")
    print(f"  Reported probability {reported:.2f}: {exact_unfavorable} unfavorable if exact; "
          f"at least about {min_if_rounded} even allowing rounding.")
