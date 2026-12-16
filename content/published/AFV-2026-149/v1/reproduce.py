from decimal import Decimal as D

# Goudazi et al., Table 2 and Results, purchasing-power-parity dollars.
threshold = D(16153)
rc, mc = D(18599), D(16804)
re, me = D("9.20"), D("9.05")
cost, effect = rc-mc, re-me
nmb_r, nmb_m = threshold*re-rc, threshold*me-mc
print(f"Arm NMBs from displayed cost/effect: robotic {nmb_r:,.2f}, manual {nmb_m:,.2f}")
print(f"Incremental NMB using published increments: {threshold*effect-cost:+,.2f}")
print(f"Incremental NMB allowing rounding of the stated increments: "
      f"{threshold*(effect-D('.005'))-(cost+D('.5')):+,.3f} to "
      f"{threshold*(effect+D('.005'))-(cost-D('.5')):+,.3f}")
print(f"Incremental NMB subtracting published arm NMBs: {129453-130066:+,}")
print(f"NMB if published arm values were exchanged, robotic minus manual: {130066-129453:+,}")
print(f"QALYs implied by exchanged arm NMBs at printed costs: "
      f"{(D(130066)+rc)/threshold:.6f}, {(D(129453)+mc)/threshold:.6f}")
print(f"Fixed-input crossover (PPP dollars/QALY): {cost/effect:,.2f}")
print(f"Incremental NMB at the prose crossover of 2000: {D(2000)*effect-cost:+,.2f}")
