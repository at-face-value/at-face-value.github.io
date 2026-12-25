"""AFV-2026-007: Option 3 annual entries from ACMA 2024 Table 17."""
from decimal import Decimal as D

benefits = [14570533, 39608664, 22802799, 9988596, 3660265, 1025556, 55398, 0, 0, 0]
costs = [74321935, 47073819, 3748780, 602851, 454310, 439666, 432344, 428683, 426853, 425938]


def pv(values):
    return sum(D(x) / D("1.07") ** t for t, x in enumerate(values))


print("undiscounted", sum(benefits), sum(costs), sum(benefits) - sum(costs))
b, c = pv(benefits), pv(costs)
print("PV_7pct_t0", b, c, b - c)
print("Table_18_reported", 83219013, 123777827, -40558813)
