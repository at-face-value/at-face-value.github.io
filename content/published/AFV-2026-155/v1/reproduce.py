from decimal import Decimal as D
from itertools import product

# Liu et al., Frontiers in Public Health 13:1508623, Table 6.
rows = {
    "Bivalent": ("140072.71", "72.78"), "Quadrivalent": ("210955.67", "81.96"),
    "Nonavalent": ("383076.21", "94.28"), "HPV": ("632078.73", "62.56"),
    "TCT": ("635192.62", "62.78"), "HPV+TCT": ("674301.31", "62.52"),
    "HPV+bivalent": ("144765.48", "72.69"), "TCT+bivalent": ("141147.99", "72.87"),
    "HPV+quadrivalent": ("216361.55", "81.92"), "TCT+quadrivalent": ("217321.32", "82.10"),
    "HPV+nonavalent": ("390579.83", "148.04"), "TCT+nonavalent": ("391613.84", "94.53"),
    "No intervention": ("184471.49", "0"),
}
rows = {name: tuple(map(D, columns)) for name, columns in rows.items()}
for index, printed in (("HPV", D("983.87")), ("TCT+nonavalent", D("193240.60"))):
    cost, effect = rows[index]
    intervals = []
    for compare, (other_cost, other_effect) in rows.items():
        if compare == index:
            continue
        dc, dq = cost - other_cost, effect - other_effect
        half = D(".01")
        assert abs(dq) > half
        bounds = [(dc+c)/(dq+q) for c,q in product((-half,half), repeat=2)]
        lower, upper = min(bounds), max(bounds)
        intervals.append((max(lower-printed, printed-upper), compare, lower, upper))
    gap, name, lo, hi = min(intervals)
    assert gap > D(".005")
    print(f"{index}: closest to printed ICER {printed:.2f} is {name}, interval [{lo:.2f}, {hi:.2f}].")
c0, q0 = rows["No intervention"]
ch, qh = rows["HPV"]
print(f"HPV versus no intervention: {(ch-c0)/(qh-q0):,.2f}.")
c, q = rows["TCT+nonavalent"]
ca, qa = rows["HPV+nonavalent"]
assert c-ca > D(".01") and qa-q > D(".01")
print(f"HPV+nonavalent costs {c-ca:.2f} less and gives {qa-q:.2f} more QALYs than TCT+nonavalent.")
