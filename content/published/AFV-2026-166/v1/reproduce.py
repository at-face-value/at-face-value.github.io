"""Audit denominators and conditional time-cost reconciliation for Tips by Text."""
from decimal import Decimal as D

message_total, school_total = D("1210.08"), D("579.60")
pupils, years = D(25), D(3)
school_then = school_total / (years * D(30))
message_then = message_total / (years * pupils)
consistent = (message_total + school_total) / (years * pupils)
external = D("2323.55") / (years * pupils)
print(f"School cost at 25 pupils: GBP {school_total/(years*pupils):.2f}")
print(f"School cost at 30 pupils: GBP {school_then:.2f}")
print(f"Mixed-denominator total: GBP {school_then+message_then:.2f}")
print(f"Total at 25 pupils: GBP {consistent:.4f}; at 30 pupils: GBP {(message_total+school_total)/90:.2f}")
print(f"BIT-supported annualised cost: GBP {external:.2f}")
staff_case = (message_total/years + D("26.5")*15 + 5) / pupils
print(f"Conditional annual 26.5 hours and GBP 5 in other school costs: GBP {staff_case:.4f}")
assert school_then == D("6.44")
assert consistent < external < staff_case
