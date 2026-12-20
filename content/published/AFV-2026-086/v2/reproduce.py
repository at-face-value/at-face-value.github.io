"""Bound one Table 5 Etrasimod PSA cell from two surrounding thresholds."""
from decimal import Decimal as D

draws = 1000
lower_wtp, middle_wtp, upper_wtp = 27000, 30000, 34000
lower_wins, middle_wins, upper_wins = 938, 644, 951
middle_weight = D(middle_wtp - lower_wtp) / (upper_wtp - lower_wtp)
# On one draw, net monetary benefit at the interior point is a convex
# combination of the same draw's endpoint net monetary benefits.
joint_lower_bound = lower_wins + upper_wins - draws
rounded_lower_bound = D("93.8") + D("95.1") - D(".10") - 100
rounded_middle_max = D("64.4") + D(".05")
print(f"Weight on upper-threshold net benefit: {middle_weight:.6f}")
print(f"Minimum count with positive net monetary benefit at EUR {middle_wtp:,}: {joint_lower_bound}/{draws}")
print(f"Published count at that threshold: {middle_wins}/{draws}")
print(f"Minimum difference on the 1,000-draw scale: {joint_lower_bound-middle_wins} draws")
print(f"Minimum percentage-point difference allowing half-unit display rounding: {rounded_lower_bound-rounded_middle_max}")
assert joint_lower_bound == 889
assert joint_lower_bound > middle_wins
