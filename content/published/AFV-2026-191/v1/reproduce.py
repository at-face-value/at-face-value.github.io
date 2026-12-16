"""Compare two summaries of 10,000 NPV draws in Mohammad et al., Table 9."""
from decimal import Decimal as D

draws, positive_pct, q05 = 10000, D("92.3"), D("3.8")
rounded_positive_upper = positive_pct + D(".05")
fewest_nonpositive = draws - int(draws * rounded_positive_upper / 100)
# Allow one extra nonpositive order statistic to cover interpolation conventions.
generous_nonpositive_limit = 501
required_positive_pct = D(100) * (draws-generous_nonpositive_limit) / draws
print(f"Minimum nonpositive draws under reported rounding: {fewest_nonpositive:,}/{draws:,}")
print("Both order positions 500 and 501 are necessarily nonpositive.")
print(f"Published fifth percentile: +RM {q05:.1f}m")
print(f"Even with {generous_nonpositive_limit} nonpositive draws allowed, "
      f"positive share would have to be at least {required_positive_pct:.2f}%.")
print(f"At least {required_positive_pct-rounded_positive_upper:.2f} percentage points above the rounding ceiling.")
assert fewest_nonpositive > generous_nonpositive_limit
