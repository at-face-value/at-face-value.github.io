"""Check the ten-year cohort QALY ceiling using published Ukrainian HD inputs.

Hryshchuk and Parii (2024), doi:10.36740/WLek202404123, pp. 766–769.
Python 3 standard library only.
"""
from decimal import Decimal as D

cohort, years = D(1675), 10
reported = D(6767)
def bound(utility, survival, discount):
    return cohort * utility * sum((survival / (1 + discount))**t for t in range(years))

exact = bound(D(".61"), D(".92"), D(".03"))
rounding = bound(D(".615"), D(".925"), D(".03"))
different_discount = bound(D(".615"), D(".925"), D(".025"))
print(f"Ten-year survivors from Table 1: {cohort*D('.92')**10:,.2f}")
print(f"Start-of-cycle maximum with published inputs: {exact:,.2f} QALYs")
print(f"Maximum including generous input rounding: {rounding:,.2f} QALYs")
print(f"Gap to lower endpoint of reported QALYs: {reported-D('.5')-rounding:,.2f}")
print(f"Loose rounding plus an alternate 2.5% discount: {different_discount:,.2f} QALYs")
assert exact < rounding < reported - D(".5")

from math import fsum


COHORT = 1675
RATE = 0.03
PUBLISHED_GAIN = (184, 386, 627, 900, 1197, 1511, 1837, 2172, 2511, 2851, 3191)
PUBLISHED_TRANSPLANT_SURVIVAL = (1675, 1652, 1599, 1548, 1500, 1453, 1409, 1366,
                                1325, 1286, 1248)


def discounted(values, exponents):
    return fsum(value / (1 + RATE) ** exponent for value, exponent in zip(values, exponents))


transplant = [(COHORT, 0.0)]
dialysis = [(COHORT, 0.0)]
for year in range(10):
    working, rejected = transplant[-1]
    graft_survives = 0.716 if year == 0 else 0.976
    graft_rejects = 0.270 if year == 0 else 0.010
    transplant.append((graft_survives * working, graft_rejects * working + 0.92 * rejected))
    uncomplicated, complicated = dialysis[-1]
    dialysis.append((0.81 * uncomplicated + 0.05 * complicated,
                     0.11 * uncomplicated + 0.87 * complicated))

assert tuple(round(sum(states)) for states in transplant) == PUBLISHED_TRANSPLANT_SURVIVAL
transplant_rewards = [0.72 * working + 0.59 * rejected for working, rejected in transplant]
dialysis_rewards = [0.61 * regular + 0.55 * complicated for regular, complicated in dialysis]
fig_exponents = (0, *range(10))
incremental_rewards = [intervention - comparator
                       for intervention, comparator in zip(transplant_rewards, dialysis_rewards)]
fig_gains = tuple(round(discounted(incremental_rewards[:stop], fig_exponents[:stop]))
                  for stop in range(1, 12))
assert fig_gains == PUBLISHED_GAIN

options = (
    ("Eleven periods, exponents 0, 0, 1, ... 9", transplant_rewards, dialysis_rewards, fig_exponents),
    ("Eleven periods, exponents 0 through 10", transplant_rewards, dialysis_rewards, range(11)),
    ("Ten periods, beginning-cycle rewards", transplant_rewards[:10], dialysis_rewards[:10], range(10)),
    ("Ten periods, end-cycle rewards", transplant_rewards[1:], dialysis_rewards[1:], range(1, 11)),
)
for label, tx, hd, times in options:
    tx_total, hd_total = discounted(tx, times), discounted(hd, times)
    print(f"{label}: transplant {tx_total:.6f}; dialysis {hd_total:.6f}; gain {tx_total - hd_total:.6f}")
print(f"Reproduced Figure 2: {fig_gains}")
survival_upper = [COHORT, *(value + 0.5 for value in PUBLISHED_TRANSPLANT_SURVIVAL[1:10])]
print(f"Transplant upper bound allowing figure and utility rounding: "
      f"{discounted([value * 0.725 for value in survival_upper], range(10)):.6f}")
