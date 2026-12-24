from decimal import Decimal as D

rows = [
    ("10%", "33.1", "33.3", "36.1", "16.6"),
    ("6%", "88.8", "89.1", "93.4", "70.8"),
]
for discount, revenue_down, opex_up, combined, capex_up in rows:
    a, b, c, d = map(D, (revenue_down, opex_up, combined, capex_up))
    base = a + c - b
    rounding = D("0.05") * 3
    revenue_gain = base - a
    check = base - D("1.5") * (base - d) + revenue_gain
    print(f"{discount} implied base USDm: {base}; rounding bound +/-{rounding}")
    print(f"{discount} combined stress USDm: {check}")
assert D("33.1") + D("36.1") - D("33.3") == D("35.9")
print(f"10% conflicting baseline gap USDm: {D('39.1') - D('35.9')}")
