"""Independent reconstruction of Brooks and Nguyen 2026 BIA appendix.

Inputs transcribed from publisher Appendix File 2 (mmc3.xlsx), BIA Worksheet.
Run: python check.py > check.txt
"""
from decimal import Decimal as D

population = D("459554.2")       # B8
any_care = D("0.867")            # C8
private_share = D("0.568")       # D8
standard_share = D("0.432")      # E8
standard_cost = D("809.75")      # B4, AUD per child
intervention_cost = D("361.97")  # C4
upper_cost = D("450.88")         # D4
years_multiplier = D("2.5")     # E4

private = population * any_care * private_share
standard = population * any_care * standard_share
no_care = population * (1 - any_care)
status_quo = standard * standard_cost * years_multiplier

def scenario(private_shift, standard_shift, unit_cost):
    standard_remain = standard * (1 - standard_shift)
    intervention = private * private_shift + standard * standard_shift + no_care
    total = (standard_remain * standard_cost + intervention * unit_cost) * years_multiplier
    incremental = total - status_quo
    newly_protected = standard_remain + intervention - standard
    return total, incremental, newly_protected

print(f"status quo AUDm: {status_quo / 1000000:.6f}")
rows = [
    ("base", D("0.18"), D("0.32"), intervention_cost),
    ("higher uptake", D("0.5"), D("0.5"), intervention_cost),
    ("upper unit cost", D("0.18"), D("0.32"), upper_cost),
    ("two way", D("0.5"), D("0.5"), upper_cost),
]
for label, p, s, cost in rows:
    total, incremental, protected = scenario(p, s, cost)
    print(f"{label}: total AUDm {total / 1000000:.6f}; increment AUDm {incremental / 1000000:.6f}; additional children {protected:.6f}")

base_increment = scenario(D("0.18"), D("0.32"), intervention_cost)[1]
base_children = scenario(D("0.18"), D("0.32"), intervention_cost)[2]
print(f"abstract vs base: AUDm {D('96.9') - base_increment / 1000000:.6f}; children {D('121284') - base_children:.6f}")
print(f"abstract/base increment ratio: {D('96.9') / (base_increment / 1000000):.6f}")

# Vary only F20, keeping the base private/public switches and unit costs fixed.
full_nonuser_cost = no_care * intervention_cost * years_multiplier
no_entry = base_increment - full_nonuser_cost
entry_at_parity = -no_entry / full_nonuser_cost
print(f"No entry by those without care: {no_entry / 1000000:.6f} AUDm")
print(f"Budget parity: {entry_at_parity * 100:.6f}% of no-care group, "
      f"{entry_at_parity * no_care:.2f} children")
print(f"Public protection with zero no-care entry: {base_children-no_care:.2f}")
