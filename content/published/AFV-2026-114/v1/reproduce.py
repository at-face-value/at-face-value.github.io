from decimal import Decimal as D

# Duckworth et al., p. 68 model horizon and p. 70 Base Case Results.
cost_a, cost_b = D("52736.77"), D("51484.38")
qalys_a, qalys_b = D("6.60"), D("6.12")
paper_icer, threshold = D(32979), D(30000)
increment_cost, increment_qaly = cost_a-cost_b, qalys_a-qalys_b

print(f"Printed cost increment (GBP): {increment_cost:,.2f}")
print(f"Printed QALY increment: {increment_qaly:.2f}")
print(f"ICER implied by printed increments (GBP/QALY): {increment_cost/increment_qaly:,.2f}")
print(f"ICER range allowing nearest 0.01 rounding in both printed arm QALYs: "
      f"{(increment_cost-D('.01'))/(increment_qaly+D('.01')):,.2f} to "
      f"{(increment_cost+D('.01'))/(increment_qaly-D('.01')):,.2f}")
print(f"QALY increment needed at paper ICER if printed costs apply: {increment_cost/paper_icer:.6f}")
print(f"Cost increment needed at paper ICER if printed QALYs apply (GBP): {paper_icer*increment_qaly:,.2f}")
print(f"NMB from printed inputs at GBP 30,000/QALY (GBP): {threshold*increment_qaly-increment_cost:,.2f}")
print(f"Three-year undiscounted ceiling at full health: {12*D('.25'):.2f}")
print(f"Three-year undiscounted ceiling at maximum base utility 0.756: {12*D('.25')*D('.756'):.3f}")
print(f"ICER if displayed increments represent unscaled quarter-cycle utility sums: {increment_cost/(increment_qaly*D('.25')):,.2f}")
