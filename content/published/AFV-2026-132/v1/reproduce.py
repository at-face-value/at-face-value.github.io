"""Happy Seeder published Table 8 and stated valuation inputs, rupees per hectare."""
benefit = (3794.60, 3212.35, 1328.40, 1639.25, 1077.80, 812.50)
cost = (2642.75, 743.20, 1187.10, 482.95, 598.65)
litres, days = 13.35, 5.2
methods_fuel, methods_wage = litres * 90.03, days * 438.06
baseline, total_cost = sum(benefit), sum(cost)
print(f"Table 8 sum: B {baseline:.2f}, C {total_cost:.2f}, BCR {baseline/total_cost:.6f}")
print(f"Fuel implied price {benefit[3]/litres:.6f}/L; fuel at 90.03/L {methods_fuel:.6f}")
print(f"Employment at 156.25/day {days*156.25:.3f}; employment at 438.06/day {methods_wage:.3f}")
for label, fuel, wage in (("fuel only", methods_fuel, benefit[5]), ("wage only", benefit[3], methods_wage),
                          ("both methods values", methods_fuel, methods_wage)):
    total = baseline - benefit[3] - benefit[5] + fuel + wage
    print(f"{label}: B {total:.2f}; net value {total-total_cost:.2f}; BCR {total/total_cost:.6f}")
