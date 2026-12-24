effect = 0.35
for label, costs in (
    ("Stated pilot total", (48, 50)),
    ("Awards only", (6, 8)),
    ("Awards, materials and shared teacher time", (6+2+40/94, 8+2+40/94)),
):
    low, high = costs
    print(f"{label}: USD {low:.2f} to {high:.2f} per pupil, USD {low/effect:.2f} to {high/effect:.2f} per SD")
print(f"Implied cost at published ratio: USD {18*effect:.2f} to {24*effect:.2f} per pupil")
