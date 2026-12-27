from decimal import Decimal as D
local, external = D(".14"), D(".60")
regional = [D("1353.80"),D("8007.30")]
print(f"Reported reimbursement sum: USD {sum(regional):,.2f}")
print(f"Difference between printed rates: USD {external-local:.2f} per km")
