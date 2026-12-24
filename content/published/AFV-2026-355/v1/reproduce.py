rows = (
    ("Tobacco", 355.5, 8162.9, 36.60), ("Alcohol", 794.1, 7037.1, 16.25),
    ("Physical activity", 324.5, 2028.3, 11.05), ("Salt", 284.5, 14685.2, 82.12),
    ("Clinical", 37561.7, 2535.0, .06),
)
for name, cost, benefit, shown in rows:
    upper = (benefit+.05)/(cost-.05)*1.03**15
    print(f"{name}: published {shown:.2f}; ratio {benefit/cost:.6f}; upper bound {upper:.6f}")
    assert (upper < 1) if name == "Clinical" else (upper < shown-.005)
