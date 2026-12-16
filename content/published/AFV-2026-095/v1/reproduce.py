"""Audit the programme cost and medicine price conversion in Wikman-Jorgensen et al."""
from decimal import Decimal as D

weekly_total = D("830.66")
units_per_model_period = D(26)
medicine_list_price = D("21088.55")
reported_threshold = D("769.36")
benchmark = D("33395.59")
base_icer = D("20342776")
all_in_cost = weekly_total * units_per_model_period
non_medicine_cost = all_in_cost - medicine_list_price
medicine_ceiling = reported_threshold - non_medicine_cost
slope = (base_icer - benchmark) / (all_in_cost - reported_threshold)
print(f"Base all-in programme cost per 26 weeks: EUR {all_in_cost:,.2f}")
print(f"Implied non-medicine cost per 26 weeks (base): EUR {non_medicine_cost:,.2f}")
print(f"Full programme threshold per modeled week: EUR {reported_threshold/units_per_model_period:.6f}")
print(f"Conditional medicine-only ceiling at the same fixed non-medicine cost: EUR {medicine_ceiling:,.2f}")
print(f"Percentage reduction from published list to conditional medicine price: "
      f"{100*(1-medicine_ceiling/medicine_list_price):.3f}%")
print(f"Conditional ICER if all-in ceiling is paid for medicine alone: "
      f"EUR {benchmark+non_medicine_cost*slope:,.2f} per QALY")
assert D("260.5") < medicine_ceiling < D(261)
