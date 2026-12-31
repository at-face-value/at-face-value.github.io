# Section VI temporary shelter assumptions and reported fiscal totals.
lower = 0.63 * 522 + 0.76 * 146
upper = 0.63 * 616 + 0.76 * 184
print(f"Initial modeled shelter households: {lower:.2f} to {upper:.2f}")
print(f"Repeat modeled shelter episodes using rounded inputs: {round(lower) * .38:.2f} to {round(upper) * .38:.2f}")
print(f"Repeat episodes if the conflicting 548 figure were used: {548 * .38:.2f}")
print(f"Scope of implied cost difference at the model unit cost: USD {(548 - 528) * .38 * 11500:,.0f}")
print(f"Printed fiscal range over the pilot appropriation: {10.6 / 3.85:.2f} to {12.9 / 3.85:.2f}")
