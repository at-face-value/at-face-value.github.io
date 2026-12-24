"""Reconstruct the two central cash flows using the disclosed inputs."""
from decimal import Decimal as D

costs = {0: D("777.18"), 1: D("777.18")}
adjusted = dict(costs)
adjusted[15] = D(1605)
early_gains = [D("383.33") - D("307.63"), D(".35") * D("254.39")]
late_gain = D("498.45") - D("363.83")

def pv(flows, rate):
    return sum(value / (1 + rate) ** t for t, value in flows.items())

def ratio(benefits, spending, rate):
    return pv(benefits, rate) / pv(spending, rate)

def irr(benefits, spending):
    low, high = D(0), D(1)
    for _ in range(80):
        mid = (low + high) / 2
        if ratio(benefits, spending, mid) > 1:
            low = mid
        else:
            high = mid
    return (low + high) / 2

for index, gain in enumerate(early_gains, start=1):
    benefits = {age-1: 12*(gain if age<31 else late_gain) for age in range(20,66)}
    r3 = ratio(benefits, adjusted, D(".03"))
    r11 = ratio(benefits, adjusted, D(".11"))
    unadjusted = ratio(benefits, costs, D(".11"))
    root = irr(benefits, adjusted)
    assert abs(r3 - [D("7.68"), D("8.01")][index-1]) < D(".01")
    assert round(root*100, 2) == [D("10.37"), D("10.74")][index-1]
    assert r11 < 1 and unadjusted > 1
    print(f"Return {index}: adjusted BCR at 3% {r3:.5f}, at 11% {r11:.5f}; adjusted IRR {root*100:.5f}%")
    print(f"  Without schooling costs at 11%: {unadjusted:.5f}")


