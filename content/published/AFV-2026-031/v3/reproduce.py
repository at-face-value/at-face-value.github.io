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

from decimal import Decimal as D


discount = D("1.03")
attainment = (D(1) / 3, D(2) / 3, D(1))
gain = D(".850") - D(".666")
students = 10000

# Xie et al. version of record, Tables 12–13 and equations (9)–(10).
annual_costs = [300, 200, 150]
pv_cost = sum(D(value) * students / discount ** year
              for year, value in enumerate(annual_costs))

for level, expenditures in [
    ("primary", (13592, 13067, 12529)),
    ("secondary", (22286, 21664, 20995)),
]:
    literal_benefits = sum(gain * share * expenditures[0] * students / discount ** year
                           for year, share in enumerate(attainment))
    annual_benefits = sum(gain * share * expenditure * students / discount ** year
                          for year, (share, expenditure) in enumerate(zip(attainment, expenditures)))
    annual_net = annual_benefits - pv_cost
    print(f"{level}: literal Eq. 9 gross PV CNY {literal_benefits:.2f}")
    print(f"  annual spending gross PV CNY {annual_benefits:.2f}, costs {pv_cost:.2f}, net {annual_net:.2f}")
    print(f"  annual spending gross BCR {annual_benefits / pv_cost:.8f}, net/cost {annual_net / pv_cost:.8f}")
    if level == "primary":
        assert round(annual_net, 2) == D("39272781.59")
        assert round(annual_net / pv_cost, 2) == D("6.18")
    else:
        assert round(annual_net, 2) == D("69526831.19")
        assert round(annual_net / pv_cost, 2) == D("10.94")
