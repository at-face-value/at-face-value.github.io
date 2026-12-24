FLOWS = (
    (2026, 0, 0, 0, 0, 0),
    (2027, 0, 0, 6827, 0, -6827),
    (2028, 0, 0, 9103, 0, -9103),
    (2029, 0, 0, 9103, 0, -9103),
    (2030, 0, 0, 9103, 0, -9103),
    (2031, 0, 0, 6827, 0, -6827),
    (2032, 0, 0, 4551, 0, -4551),
    (2033, 7082, 5992, 0, 715, 12358),
    (2034, 6969, 6112, 0, 715, 12366),
    (2035, 6861, 6234, 0, 715, 12380),
    (2036, 6756, 6358, 0, 715, 12400),
    (2037, 6655, 6486, 0, 715, 12425),
    (2038, 6557, 6615, 0, 715, 12457),
    (2039, 6462, 6748, 0, 715, 12495),
    (2040, 6371, 6883, 0, 715, 12539),
    (2041, 6283, 7020, 0, 715, 12588),
    (2042, 6070, 7161, 0, 715, 12516),
    (2043, 5865, 7304, 0, 715, 12454),
    (2044, 5667, 7450, 0, 715, 12402),
    (2045, 5475, 7599, 0, 715, 12359),
    (2046, 5290, 7751, 0, 715, 12326),
    (2047, 5111, 7906, 0, 715, 12302),
    (2048, 4938, 8064, 0, 715, 12287),
    (2049, 4771, 8225, 0, 715, 12282),
    (2050, 4610, 8390, 0, 715, 12297),
    (2051, 4454, 8558, 0, 715, 12317),
    (2052, 4303, 8729, 0, 715, 12346),
    (2053, 4158, 8903, 0, 715, 12384),
    (2054, 4017, 9081, 0, 715, 12430),
    (2055, 3881, 9263, 0, 715, 12484),
    (2056, 3750, 9448, 0, 715, 12546),
    (2057, 3623, 9637, 0, 715, 12616),
    (2058, 3501, 9830, 0, 715, 12694),
    (2059, 3382, 10027, 0, 715, 12780),
    (2060, 3268, 10227, 0, 715, 12874),
    (2061, 3158, 10432, 0, 715, 12976),
    (2062, 3051, 10640, 0, 715, 12297),
)

def npv(rate, values):
    return sum(value / (1 + rate)**period for period, value in enumerate(values, 1))

def irr(values):
    lower, upper = 0.0, 0.5
    assert npv(lower, values) > 0 > npv(upper, values)
    for _ in range(70):
        middle = (lower+upper)/2
        if npv(middle, values) > 0:
            lower = middle
        else:
            upper = middle
    return (lower+upper)/2

base = [non_ghg+ghg-capital-operating for year, non_ghg, ghg, capital, operating, reported in FLOWS]
without_ghg = [value-row[2] for value,row in zip(base, FLOWS)]
stressed = [value-0.20*row[4] for value,row in zip(base, FLOWS)]
for i, row in enumerate(FLOWS):
    if 2050 <= row[0] <= 2061:
        assert abs(row[-1]-base[i+1]) <= 1
        print(f"{row[0]}: reported {row[-1]}, same-year {base[i]}, next-year {base[i+1]}")
assert FLOWS[-1][-1] == FLOWS[2050-2026][-1]
print(f"2062 same-year net {base[-1]}, reported {FLOWS[-1][-1]}")
for name, series in (("Base", base), ("Exclude GHG", without_ghg), ("Maintenance +20%", stressed)):
    print(f"{name}: IRR {irr(series):.6%}, NPV at 9% {npv(.09, series):,.4f} Nu million")
print(f"Maintenance NPV change: {npv(.09, base)-npv(.09, stressed):,.4f} Nu million")
