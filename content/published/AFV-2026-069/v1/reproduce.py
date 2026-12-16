"""Reproduce the annual and cumulative comparisons in AFV-2026-069.

Run: python release_v1.py
Source: Alma Economics, January 2026 final report, printed pp. 1 and 8–10.
https://resonance.ltd.uk/images/uploads/media/Alma_Economics_Report_2025.pdf
Figures 5–6 chart labels are rounded in GBP millions at 2025 prices.
"""

from decimal import Decimal, ROUND_HALF_UP


def one_decimal(amount):
    return amount.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


capital = Decimal("800")
annual_ta, annual_services, annual_wellbeing = 38, 21, 89
annual_total = Decimal(annual_ta + annual_services + annual_wellbeing)
annual_per_pound = annual_total / capital
executive_rate = Decimal("1.90")
print(f"Annual modelled benefits, 2030 and 2035: GBP {annual_total}m")
print(f"Annual modelled benefits per GBP 1 deployed: GBP {annual_per_pound}")
print(f"Executive figure / implied annual figure: {executive_rate / annual_per_pound:.3f}")
print(f"Annual benefit necessary to support the executive figure on the same capital: "
      f"GBP {capital * executive_rate:,.0f}m")
print(f"Annual public savings only per GBP 1: "
      f"GBP {Decimal(annual_ta + annual_services) / capital:.3f}")

published_horizons = {1: "1.9", 5: "9.3", 10: "18.5", 20: "37.0"}
for years, expected in published_horizons.items():
    calculated = annual_per_pound * 10 * years
    assert one_decimal(calculated) == Decimal(expected)
    print(f"{years:2d} years per GBP 10m: GBP {calculated}m (Table 1: {expected}m)")

annual_chart_labels = (
    ("Temporary accommodation", [14, 19, 23, 28, 34], annual_ta, 349),
    ("Public services", [10, 12, 14, 16, 19], annual_services, 196),
    ("Wellbeing", [35, 46, 54, 65, 79], annual_wellbeing, 811),
)
for label, early, plateau, figure7 in annual_chart_labels:
    through_2030 = sum(early) + plateau
    through_2035 = sum(early) + 6 * plateau
    print(f"{label}: GBP {through_2030}m through 2030, GBP {through_2035}m through 2035 "
          f"(rounded chart sums); Figure 7: GBP {figure7}m")
aggregate = sum(item[3] for item in annual_chart_labels)
print(f"Figure 7's GBP {aggregate:,}m / 2030 capital: GBP {Decimal(aggregate) / capital} "
      "cumulative per GBP 1, applying the 2030 denominator")
