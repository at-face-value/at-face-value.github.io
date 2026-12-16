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
