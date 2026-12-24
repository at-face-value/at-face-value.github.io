ANNUAL_NET = (
    (2025, -2283.8),
    (2026, -7993.3),
    (2027, -1141.9),
    (2028, 1650.6),
    (2029, 1673.6),
    (2030, 1683.9),
    (2031, 1686.6),
    (2032, 1683.2),
    (2033, 1680.9),
    (2034, 1675.7),
    (2035, 1670.3),
    (2036, 1662.4),
    (2037, 1656.7),
    (2038, 619.2),
    (2039, 1649.2),
    (2040, 765.3),
    (2041, 1642.8),
    (2042, 1640.3),
    (2043, 1637.8),
    (2044, 1632.8),
    (2045, 1630.3),
    (2046, 1627.8),
    (2047, 1625.3),
)

def npv(flows,r):
    return sum(value/(1+r)**t for t,value in enumerate(flows))

def irr(flows):
    lo,hi = .09,.12
    assert npv(flows,lo)>0>npv(flows,hi)
    for _ in range(60):
        m=(lo+hi)/2
        if npv(flows,m)>0:
            lo=m
        else:
            hi=m
    return (lo+hi)/2

flows = [value for _,value in ANNUAL_NET]
low, high = [irr([v+d for v in flows]) for d in (-.05,.05)]
assert high < .1095
print(f"NPV at 9% in table units: {npv(flows,.09):.6f}")
print(f"Root {irr(flows):.8%}; bounds [{low:.8%}, {high:.8%}]")
print(f"NPV at 11% in table units: {npv(flows,.11):.6f}")
