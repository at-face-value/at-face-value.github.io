"""Tonga–Fiji submarine cable completion, December 2020. Tables A9.4 and A9.5."""
from decimal import Decimal as D

# Year, incremental benefits, nonincremental benefits, gross benefits,
# capital costs, operating costs, gross costs, printed net series. USD thousands.
annual = """
2012 0 0 0 2200 0 2200 -2200
2013 0 0 0 21054 0 21054 -21054
2014 2538 957 3495 628 1268 1897 1598
2015 3215 957 4172 0 1268 1268 2904
2016 3998 957 4955 0 1268 1268 3687
2017 6080 1209 7289 6285 1268 7553 -264
2018 7297 1639 8936 1257 1268 2525 6411
2019 8055 1745 9800 0 1268 1268 8532
2020 9362 1859 11221 0 1268 1268 9953
2021 8697 1865 10561 0 1268 1268 9293
2022 8576 1874 10450 0 1268 1268 9182
2023 8672 1886 10558 0 1268 1268 9290
2024 8749 1865 10614 0 1268 1268 9346
2025 8642 1845 10487 0 1268 1268 9218
2026 8722 1823 10545 0 1268 1268 9277
2027 8803 1802 10605 0 1268 1268 9336
2028 8884 1781 10665 0 1268 1268 9397
2029 8775 1760 10535 0 1268 1268 9267
2030 8828 1739 10567 0 1268 1268 9299
2031 8909 1719 10627 0 1268 1268 9359
2032 8812 1698 10510 0 1268 1268 9241
2033 8812 1675 10487 0 1268 1268 9219
2034 8812 1653 10464 0 1268 1268 9196
2035 8812 1630 10442 0 1268 1268 9174
2036 8812 1608 10420 0 1268 1268 9152
2037 8812 1586 10398 0 1268 1268 9130
2038 8812 1565 10376 0 1268 1268 9108
"""
labels = ("Incremental benefits", "Nonincremental benefits", "Gross benefits",
          "Capital cost", "Operating cost", "Gross costs", "Net benefits")
printed = tuple(map(D, ("41562", "9188", "50750", "20489", "7027", "27516", "20359")))
years, *columns = zip(*(tuple(map(D, line.split())) for line in annual.strip().splitlines()))
assert years == tuple(range(2012, 2039))


def pv(values, rate=D(".12"), first_period=1):
    return sum(value / (1 + rate) ** period for period, value in enumerate(values, first_period))


def positive_irr(values):
    lower, upper = D(".2"), D(".25")
    assert pv(values, lower) > 0 > pv(values, upper)
    for _ in range(70):
        rate = (lower + upper) / 2
        if pv(values, rate) > 0:
            lower = rate
        else:
            upper = rate
    return (lower + upper) / 2


reconstructed = tuple(pv(column) for column in columns)
print("Present values, USD thousands; 12%, 2012 as period one")
for name, actual, summary in zip(labels, reconstructed, printed):
    print(f"{name}: from rows {actual:.6f}; printed {summary:.0f}")

annual_rounding = pv([D(".5")] * len(years)) + D(".5")
assert all(abs(reconstructed[i] - printed[i]) > annual_rounding for i in range(6))
assert reconstructed[-1].quantize(D(1)) == printed[-1]
assert abs(reconstructed[2] - reconstructed[5] - reconstructed[-1]) < 1
print(f"Maximum PV discrepancy from rounding one column and its PV: {annual_rounding:.6f}")
print(f"Gross subtraction from printed PV cells: {printed[2] - printed[5]:.0f}")
print(f"Gross subtraction from annual columns: {reconstructed[2] - reconstructed[5]:.6f}")
print(f"Printed gross subtraction less headline NPV: {printed[2] - printed[5] - printed[6]:.0f}")
print(f"Net series EIRR near reported root: {positive_irr(columns[-1]):.6%}")
for i, name, expected in ((3, "Capital", D("18064")), (4, "Operating", D("19566"))):
    sensitive = reconstructed[-1] - D(".10") * reconstructed[i]
    using_printed = printed[-1] - D(".10") * printed[i]
    assert sensitive.quantize(D(1)) == expected
    print(f"{name} cost +10%: using annual columns {sensitive:.6f}; "
          f"reported sensitivity {expected:.0f}; using printed cost PV {using_printed:.3f}")
