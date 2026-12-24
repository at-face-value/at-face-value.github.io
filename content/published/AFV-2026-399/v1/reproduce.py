capital = [7.4,18.5,25.9,18.5,3.7]
rate = .06
pv_capital = sum(cost/(1+rate)**n for n,cost in enumerate(capital))
level_om = sum(sum(capital)*.0485/(1+rate)**n for n in range(1,21))
assert round(level_om,1) == 41.2
print(f"Nominal CAPEX {sum(capital):.3f}; its PV {pv_capital:.6f}; modelled level O&M PV {level_om:.6f}")
print(f"Reported costs minus CAPEX PV {104.2-pv_capital:.6f}; headlined NPV {249.3-104.2:.3f}")
for om in (35.9,41.2):
    cost = pv_capital + om
    print(f"O&M PV {om:.1f}; all-in PV {cost:.6f}; NPV {249.3-cost:.6f}")
