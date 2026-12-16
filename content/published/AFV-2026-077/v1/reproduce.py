"""Check ADB Uzbekistan project 54272-001, Economic Analysis, Annex 3, p.5."""
from decimal import Decimal as D
from itertools import product

# Table 1 annual flows, thousands of US dollars, 2024 to 2049.
cap = [9116, 29158, 29158, 19559, 1710, 68, 45] + [0] * 19
om = [0] * 5 + [1991] * 21
water = [0] * 5 + [13866, 10926, 11007, 15892, 16196, 17154, 16071, 16621,
                   15631, 15025, 20263, 21032, 20578, 20438, 20419, 20468,
                   18848, 19881, 19348, 19091, 19158]
resource = [0] * 5 + [88, 69, 70, 100, 102, 108, 101, 104, 98, 94, 126,
                     130, 127, 126, 125, 125, 115, 121, 118, 116, 116]
climate = [0] * 5 + [435, 444, 453, 462, 471, 481, 490, 500, 510, 520, 531,
                    541, 552, 563, 575, 586, 598, 610, 622, 634, 647]
net = [-9116, -29158, -29158, -19559, -1710, 12331, 9403, 9539, 14464, 14778,
       15752, 14671, 15235, 14248, 13648, 18929, 19713, 19267, 19136, 19128,
       19189, 17570, 18622, 18097, 17850, 17930]
displayed = {0: 19251, 1: 11594, 2: 17437, 3: 8528, 4: 281}


def npv(flow, rate=D(".09"), period_offset=1):
    return sum(D(value) / (1 + rate) ** (i + period_offset)
               for i, value in enumerate(flow))


def irr(flow):
    low, high = D(0), D(".5")
    for _ in range(65):
        mid = (low + high) / 2
        if npv(flow, mid) > 0:
            low = mid
        else:
            high = mid
    return 100 * (low + high) / 2


def scenario(capital_factor, om_factor, benefits_factor):
    return [benefits_factor * (w + r + g) - capital_factor * c - om_factor * o
            for c, o, w, r, g in zip(cap, om, water, resource, climate, strict=True)]


def main():
    benefit = [a + b + c for a, b, c in zip(water, resource, climate, strict=True)]
    print("NPV from printed net flows: " f"{npv(net):.6f}; EIRR {irr(net):.6f}%")
    print("Component PVs: cap " f"{npv(cap):.6f}, O&M {npv(om):.6f}, benefit {npv(benefit):.6f}")
    factors = [
        ("Base", (1, 1, 1)),
        ("Case 1", ("1.10", 1, 1)),
        ("Case 2", (1, "1.10", 1)),
        ("Case 3", (1, 1, ".90")),
        ("Case 4, printed two changes", ("1.10", 1, ".90")),
        ("Case 4, all three changes in paragraph 14", ("1.10", "1.10", ".90")),
    ]
    for row, (label, vals) in enumerate(factors):
        flow = scenario(*(D(i) for i in vals))
        calc = npv(flow)
        # Conservative: treat every component in every row as independently
        # rounded to one thousand, including cells identified as zero.
        cap_f, om_f, benefit_f = map(D, vals)
        round_bound = D(".5") * (cap_f + om_f + 3 * benefit_f) * npv([1] * len(net))
        observed = f"; reported {displayed[row]:,}; gap {calc-displayed[row]:+.3f}" if row in displayed else ""
        if row == 3:
            restricted_benefit = [n + D(".1")*(r+g) for n, r, g in zip(flow, resource, climate, strict=True)]
            print(f"Case 3 if only incremental water consumption benefits change: {npv(restricted_benefit):.6f}")
        print(f"{label}: NPV {calc:.6f}, EIRR {irr(flow):.6f}%, "
              f"including display rounding <= {round_bound + D('.5'):.3f}{observed}")
    joint_two = displayed[1] + displayed[3] - displayed[0]
    joint_three = displayed[1] + displayed[2] + displayed[3] - 2 * displayed[0]
    print(f"Joint NPV implied by published individual stress cases: two {joint_two}, three {joint_three}")
    print(f"Half-unit display bound on two-shock interaction residual: +/-{D('.5') * 4:.1f}")
    print(f"Percent of actual discounted O&M implied by joint adjustment: "
          f"{100 * (joint_two - displayed[4]) / npv(om):.6f}%")
    print(f"Implied 10% shock bases (capital, O&M, benefits): "
          f"{10*(displayed[0]-displayed[1])}, {10*(displayed[0]-displayed[2])}, "
          f"{10*(displayed[0]-displayed[3])}")
    print(f"Printed net flows at time 0, or at time 1 omitting the last operating row: "
          f"{npv(net, period_offset=0):.3f}, {npv(net[:-1]):.3f}")
    for offset, keep_last in product((0, 1), (False, True)):
        flow = scenario(D("1.1"), D(1), D(".9"))
        if not keep_last:
            flow.pop()
        print(f"Two shocks, time offset {offset}, keep final row {keep_last}: "
              f"{npv(flow, period_offset=offset):.3f}")
    assert round(npv(net)) == displayed[0]
    assert round(irr(net), 2) == D("11.41")
    assert abs(joint_two - displayed[4]) > 2
    assert abs(joint_three - displayed[4]) > 3


if __name__ == "__main__":
    main()
