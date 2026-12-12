"""Reproduce the approximate sector split quoted by KPMG. Python stdlib only."""
gross = 3.1  # A$ million, KPMG executive summary p.6
justice_share = 2 / 3  # KPMG: approximately two thirds
justice = gross * justice_share
other = gross - justice
print(f"Gross all-sector impact: A${gross:.1f}m")
print(f"Approximate justice impact: A${justice:.2f}m")
print(f"Approximate other impact: A${other:.2f}m")
print(f"Benchbook overstatement of justice-boundary amount: A${other:.2f}m")
