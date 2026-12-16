from decimal import Decimal as D

# NRCS Upper Turtle River Dam 10 Economics Analysis, Table 52.
capital_and_charges = sum([11125268, 529739, 670402, 287327, 7421095, 1812924])
maintenance = 332921
benefits = D(3890677)
published_cost = capital_and_charges-maintenance
expense_cost = capital_and_charges+maintenance
print(f"Six cost magnitudes (USD): {capital_and_charges:,}")
print(f"Treating O&M as a credit reproduces published costs (USD): {published_cost:,}")
print(f"Treating O&M as an expense gives costs (USD): {expense_cost:,}")
print(f"Cost difference (USD): {expense_cost-published_cost:,}")
for label, cost in (("published", published_cost), ("expense case", expense_cost)):
    print(f"{label}: present net benefits USD {benefits-cost:,.0f}; BCR {benefits/cost:.9f}")
annual_excluding_maintenance = sum([432439, 20591, 26059, 11168, 288458, 70468])
print(f"Annual equivalent, credit vs expense (USD): "
      f"{annual_excluding_maintenance-12941:,} and {annual_excluding_maintenance+12941:,}")
assert abs(annual_excluding_maintenance-12941-836243) <= 1
