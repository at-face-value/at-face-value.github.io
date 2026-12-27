from decimal import Decimal as D
totals = [D("373425.21"),D("136377.48")]
assert sum(totals) == D("509802.69")
for years in (8,10):
    print(f"{years} years: USD {sum(totals)/years:,.2f} annually")
