"""Mokri et al. Table 3 CHAMPION mortality scenario and displayed precision."""
cost, effect, ratio = 20162, 1.6, 19148
print(f"Displayed-input ratio: {cost/effect:.6f} EUR/QALY")
print(f"Ratio range at reported cost/QALY rounding: {(cost-.5)/(effect+.05):.6f} to {(cost+.5)/(effect-.05):.6f}")
print(f"Effect at displayed cost and ratio: {cost/ratio:.9f} QALY")
print(f"Cost at displayed effect and ratio: {effect*ratio:.2f} EUR")
print(f"Displayed-input cost per QALY differs from displayed ratio by {(cost/effect/ratio-1):+.4%}")
for name, cash, qaly, published in (("MONITOR-HF mortality", 9782, .45, 21777), ("No mortality effect", 7588, .33, 23470)):
    lower, upper = (cash-.5)/(qaly+.005), (cash+.5)/(qaly-.005)
    print(f"{name}: printed ICER {published}; rounding range {lower:.3f} to {upper:.3f}")
print(f"Incremental NMB at EUR 50000 with displayed inputs: {50000*effect-cost:.2f} EUR")

print(f'CHAMPION incremental QALYs implied by cost and ratio: {20162 / 19148:.9f}')
print(f'Incremental net benefit using dissertation displayed QALYs: EUR {50000 * 1.05 - 20162:.2f}')
