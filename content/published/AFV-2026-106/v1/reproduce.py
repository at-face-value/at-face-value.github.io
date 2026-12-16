"""Back out the common incremental cost from two sensitivity endpoints.

Kubor et al. (2026), doi:10.1186/s12962-025-00699-5, Tables 2–4.
Use percentage points for home death and signed hospital days for LOS.
Python 3 standard library only.
"""
from decimal import Decimal as D

los, home = D("-5.7"), D("21.8")
baseline = D("-4312")
rows = (
    ("Inpatient", 4709 - 9690, (780, 1876), (-243, -152)),
    ("Pharmaceutical", 3002 - 2510, (1119, 1543), (-193, -202)),
    ("Home care", 281, (4284, 4053), (-195, -200)),
    ("Para-clinical", 668 - 798, (4177, 4165), (-199, -196)),
    ("Outpatient", 201 - 174, (755, 756), (-197, -198)),
)

def interval(ratio, effect):
    values = [
        (D(ratio) + rounding_ratio) * (effect + rounding_effect)
        for rounding_ratio in (D("-.5"), D(".5"))
        for rounding_effect in (D("-.1"), D(".1"))
    ]
    return min(values), max(values)

failed = 0
for category, cost_difference, los_ratios, home_ratios in rows:
    for change, los_ratio, home_ratio in zip((D(".2"), D("-.2")), los_ratios, home_ratios):
        a = interval(los_ratio, los)
        b = interval(home_ratio, home)
        compatible = max(a[0], b[0]) <= min(a[1], b[1])
        failed += not compatible
        modeled = baseline + change * cost_difference
        print(f"{category}, {change:+.0%}: LOS USD {los_ratio*los:,.2f}, "
              f"home-death USD {home_ratio*home:,.2f}, "
              f"rounding-compatible: {compatible}; both-arm example USD {modeled:,.2f}")
        assert modeled < 0
print(f"Incompatible pairs: {failed}/10")
assert failed == 8
