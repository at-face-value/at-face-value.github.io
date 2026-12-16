"""Reproduce the published five-year results and bound feasible QALYs."""

from math import ceil


years = 5
max_living_utility = max(0.75, 0.66)
uncapped_accrual = years * max_living_utility
whole_cycle_accrual = ceil(years * 365.25 / 21) * 21 / 365.25 * max_living_utility
intervention = 4.789
comparator = 4.303
incremental_cost = 322_220.44 - 276_538.67
incremental_qaly = intervention - comparator
qaly_needed = incremental_cost / 100_000

print(f"Undiscounted utility ceiling: {uncapped_accrual:.6f} QALYs")
print(f"Ceiling counting the last partial 21-day cycle in full: {whole_cycle_accrual:.6f} QALYs")
for arm, published in (("BrECADD", intervention), ("eBEACOPP", comparator)):
    assert published - 0.0005 > whole_cycle_accrual
    print(f"{arm}: reported {published:.3f}; gap above ceiling {published - uncapped_accrual:.3f}; "
          f"minimum mean utility if everyone alive {published / years:.4f}")
print(f"Printed increments: USD {incremental_cost:,.2f}, {incremental_qaly:.3f} QALYs")
print(f"Printed-input ICER: USD {incremental_cost / incremental_qaly:,.2f} per QALY")
print(f"Gain implied by the displayed ICER: {incremental_cost / 94_013.50:.5f} QALYs")
print(f"Break-even gain at USD 100,000 per QALY: {qaly_needed:.6f} QALYs")
