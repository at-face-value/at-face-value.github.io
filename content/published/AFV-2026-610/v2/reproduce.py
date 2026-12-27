from decimal import Decimal as D
point, lower, upper = map(D,[".023","-.058",".011"])
print(f"Cost ratio from displayed points CAD {D(238)/point:,.2f} per QALY")
print(f"Point minus printed upper endpoint {point-upper} QALY")
