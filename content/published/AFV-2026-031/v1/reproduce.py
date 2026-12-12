from decimal import Decimal as D, getcontext
getcontext().prec = 30

# Xie et al. 2026, printed p. 17, equations (9)-(10) and Jinan paragraph.
benefit = D('39272781.59')          # Reported hypothetical PV(B), CNY.
printed_cost = D('69526831.19')     # Reported PV(C), CNY.
students = D('10000')
rate = D('0.03')
annual_cost_per_student = [D('300'), D('200'), D('150')]
reconstructed_cost = students * sum(
    c / (D(1) + rate) ** t for t, c in enumerate(annual_cost_per_student)
)
print(f'Formula PV cost (CNY): {reconstructed_cost:.2f}')
print(f'Printed PV cost (CNY): {printed_cost:.2f}')
print(f'Printed / formula cost: {printed_cost / reconstructed_cost:.6f}')
print(f'BCR, conditional on formula cost and printed benefit: {benefit / reconstructed_cost:.6f}')
print(f'BCR, conditional on printed PV cost and printed benefit: {benefit / printed_cost:.6f}')
print(f'Net benefit, conditional on printed PV cost and benefit (CNY): {benefit - printed_cost:.2f}')
