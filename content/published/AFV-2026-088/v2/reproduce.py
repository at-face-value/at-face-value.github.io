"""Reproduce the printed deterministic CS3 and CS5 scenario arithmetic in NICE HTG769."""
from decimal import Decimal as D

treatment_cost, comparator_cost, reported_delta_cost = D(45218), D(37792), D(4289)
treatment_qaly, comparator_qaly, reported_delta_qaly = D("3.049"), D("2.806"), D(".243")
reported_icer = D(25865)
dc, dq = treatment_cost - comparator_cost, treatment_qaly - comparator_qaly
q_half, money_half = D(".0005"), D(".5")
q_low, q_high = reported_delta_qaly-q_half, reported_delta_qaly+q_half
ratio_arm = ((dc-2*money_half)/q_high, (dc+2*money_half)/q_low)
ratio_inc = ((reported_delta_cost-money_half)/q_high, (reported_delta_cost+money_half)/q_low)
print(f"Difference of arm costs GBP {dc:,.0f}; printed incremental cost GBP {reported_delta_cost:,.0f}")
print(f"Difference of arm QALYs {dq:.3f}.")
print(f"ICER from arm differences GBP {dc/dq:,.2f}; rounding interval "
      f"[{ratio_arm[0]:,.2f}, {ratio_arm[1]:,.2f}]")
print(f"ICER from printed increments GBP {reported_delta_cost/dq:,.2f}; rounding interval "
      f"[{ratio_inc[0]:,.2f}, {ratio_inc[1]:,.2f}]")
print(f"Printed ICER GBP {reported_icer:,.0f} would require GBP {reported_icer*dq:,.3f} "
      f"with the displayed QALY gain.")
print(f"Keeping arm costs, implied QALY gain {dc/reported_icer:.6f}; "
      f"keeping reported incremental cost, implied QALY gain {reported_delta_cost/reported_icer:.6f}.")
assert ratio_inc[1] < reported_icer < ratio_arm[0]

print("\nCompanion scenario CS3")
arm, standard, inc, effect, ratio = D(49291), D(37792), D(8029), D(".243"), D(33017)
difference = arm - standard
print(f"CS3 arm difference GBP {difference:,.0f}; arm-based ratio GBP {difference/effect:,.2f}")
print(f"CS3 printed increment / printed QALYs: GBP {inc/effect:,.2f}")
print(f"QALYs implied by printed cost and ratio: {inc/ratio:.8f}")
print(f"CardioMEMS cost implied by increment: GBP {standard+inc:,.0f}")
print(f"CS3 arm cost under a linear midpoint approximation: GBP {2*45395-44965:,.0f}")
assert D(".2425") < inc/ratio < D(".2435")
assert (difference - 1) / D(".2435") > ratio + D(".5")
