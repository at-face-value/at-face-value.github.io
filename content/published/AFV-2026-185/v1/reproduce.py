"""Reconstruct U.S. Steel subtotals in EPA-452/R-24-008, Tables 3-8 and 3-12."""
from decimal import Decimal as D

rows = (("Capital", D("7.7"), D(32)),
        ("Annual O&M", D("4.2"), D(24)))
for label, facility_total, firm in rows:
    difference = firm - facility_total
    half_rounding = D(".5") + D(".05")
    print(f"{label}: facility subtotal USD {facility_total:.1f}m, "
          f"firm USD {firm:.0f}m, gap USD {difference:.1f}m "
          f"(rounding {difference-half_rounding:.2f}–{difference+half_rounding:.2f}m)")
    assert difference > half_rounding
print(f"Annualized: facility subtotal USD {5+23}m; printed firm USD 28m")
