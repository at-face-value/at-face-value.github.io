"""Reconstruct the World Bank P128605 completion tables, Annex 4 pp. 35 and 38."""
from decimal import Decimal as D

# Year, total benefits, capital cost, operating cost, printed cash flow (EUR million).
MUSKI = """
2024 8.58 65 1.19 -57.60
2025 9.24 0 1.28 7.96
2026 9.94 0 1.38 8.57
2027 10.70 0 1.48 9.22
2028 11.52 0 1.59 9.92
2029 12.39 0 1.71 10.68
2030 13.34 0 1.84 11.49
2031 14.35 0 1.98 12.37
2032 15.45 0 2.14 13.31
2033 16.62 0 2.30 14.32
2034 17.89 0 2.47 15.42
2035 19.25 0 2.66 16.59
2036 20.72 0 2.87 17.85
2037 22.30 0 3.08 19.21
2038 24.00 0 3.32 20.68
2039 25.82 0 3.57 22.25
2040 27.79 0 3.84 23.95
2041 29.91 0 4.14 25.77
2042 32.19 0 4.45 27.74
2043 34.64 0 4.79 29.85
2044 37.28 0 5.16 32.12
"""
# DESKI's 2024 operating cost is its printed overall cost less capital.
DESKI = """
2024 8.41 48.57 1.61 -41.77
2025 8.49 0 1.61 8.49
2026 8.58 0 1.61 8.58
2027 8.66 0 1.61 8.66
2028 8.75 0 1.61 8.75
2029 8.84 0 1.61 8.84
2030 8.93 0 1.61 8.93
2031 9.02 0 1.62 9.02
2032 9.11 0 1.62 9.11
2033 9.20 0 1.62 9.20
2034 9.29 0 1.62 9.29
2035 9.38 0 1.62 9.38
2036 9.48 0 1.62 9.48
2037 9.57 0 1.63 9.57
2038 9.67 0 1.63 9.67
2039 9.76 0 1.63 9.76
2040 9.86 0 1.63 9.86
2041 9.96 0 1.63 9.96
2042 10.06 0 1.63 10.06
2043 10.16 0 1.64 10.16
"""


def pv(values, rate=D(".06"), first_period=1):
    return sum(value / (1 + rate) ** period
               for period, value in enumerate(values, first_period))


def irr(values):
    assert values[0] < 0 and all(value > 0 for value in values[1:])
    lower, upper = D(0), D(1)
    for _ in range(60):
        trial = (lower + upper) / 2
        if pv(values, trial, first_period=0) > 0:
            lower = trial
        else:
            upper = trial
    return (lower + upper) / 2


for name, annual, stated_bcr, stated_pvb, stated_npv in (
    ("MUSKI", MUSKI, D("3.97"), D("198.74"), D("109.93")),
    ("DESKI", DESKI, D("1.62"), D("104.20"), D("56.86")),
):
    years, benefits, capital, operations, printed = zip(
        *(tuple(map(D, line.split())) for line in annual.strip().splitlines()))
    assert years == tuple(range(2024, 2024 + len(years)))
    costs = [k + o for k, o in zip(capital, operations)]
    full_net = [b - c for b, c in zip(benefits, costs)]
    b, c, cash = pv(benefits), pv(costs), pv(printed)
    rounding = pv([D(".005")] * len(years)) + D(".005")
    assert abs(b - stated_pvb) < rounding and abs(cash - stated_npv) < rounding
    print(f"{name} EUR million, 6% with 2024 as period one")
    print(f"  Benefit PV {b:.6f}; cost PV {c:.6f}; BCR {b / c:.6f}")
    print(f"  Printed cash-flow PV {cash:.6f}; benefits minus costs {b - c:.6f}")
    print(f"  IRR from printed cash flows {irr(printed):.6%}; from all costs {irr(full_net):.6%}")
    print(f"  BCR with all periods shifted one year earlier: "
          f"{pv(benefits, first_period=0) / pv(costs, first_period=0):.6f}")
    if name == "MUSKI":
        implied_cost, capital_pv = stated_pvb / stated_bcr, pv(capital)
        assert implied_cost < capital_pv and b / c < D("2.25")
        print(f"  Costs implied by printed benefit PV and BCR: {implied_cost:.6f}")
        print(f"  Capital PV alone: {capital_pv:.6f}; gross benefit / capital {b / capital_pv:.6f}")
    else:
        assert benefits[1:] == printed[1:]
        assert (b / c).quantize(D(".01")) == stated_bcr
        omitted = pv(operations[1:], first_period=2)
        assert abs(cash - (b - c) - omitted) < D("0.000001")
        print(f"  PV of operating costs after 2024: {omitted:.6f}")
