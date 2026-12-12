"""Reproduce Bates et al. 2025 Table 2 full-population cost-basis checks."""
from decimal import Decimal as D

population = D(775000)
intervention_cost = D("11.52")
adjusted_cost = D("30.24")
printed_total_cost = D(8928000)
printed_net = D(110561500)
quintile_populations = [D(x) for x in "132551 163767 162059 163379 153245".split()]
quintile_costs = [D(x) for x in "4008341 4952309 4900649 4940569 4634131".split()]
qpop, qcost = sum(quintile_populations), sum(quintile_costs)
gross = printed_net + qcost
print("reported all-pupil cost:", printed_total_cost)
print("population times direct intervention cost:", population*intervention_cost)
print("five-quintile population sum:", qpop)
print("five-quintile cost sum:", qcost)
print("quintile cost per pupil:", qcost/qpop)
print("population times adjusted cost:", population*adjusted_cost)
print("cost-basis gap:", qcost-printed_total_cost)
print("gross benefit implied by net and adjusted cost:", gross)
print("implied gross per pupil:", gross/population)
print("printed ROI from rounded per-pupil Table 1 gross/direct cost:",
      D(173)/intervention_cost)
print("conditional ROI from implied gross/adjusted cost:", gross/qcost)
print("conditional net with same gross/direct cost:", gross-printed_total_cost)
assert printed_total_cost == population*intervention_cost
assert abs(qpop-population) == 1
assert abs(qcost-population*adjusted_cost) <= D(31)
assert gross == D(133997499)
