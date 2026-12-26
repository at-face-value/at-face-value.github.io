"""Ebm et al., DOI 10.1007/s00134-025-08033-6, Tables 1 to 4."""
from decimal import Decimal as D

time_cost = 60 * 8213 * 19 + 35 * 9281 * 19
cost = D(2485050 + 187500 + 1848000 + time_cost)
assert cost == 20055235 and time_cost == 15534685
print(f"Societal training cost EUR {cost:,} including trainee time EUR {time_cost:,}")
print(f"Per trainee EUR {cost/17494:,.2f}, per qualifying trainee EUR {cost/12086:,.2f}")
print(f"At EUR 1,720 each, implied qualifying count {cost/1720:,.2f}")
for name, patients, proxy in [('Worst',3310,5500), ('Base',9281,12500)]:
    value = D(patients * proxy)
    print(f"{name}: {patients:,} x EUR {proxy:,} = EUR {value:,} monthly modelled value")
    print(f"  One-month ROI {value/cost-1:.4%}, payback {30*cost/value:.4f} days on a 30-day month")
    if name == 'Worst':
        assert value == 18205000 and 33 < 30*cost/value < D('33.05')
        print(f"  Modelled first month shortfall EUR {cost-value:,}")
        print(f"  Required net benefit per modelled admission in 30 days: EUR {cost/patients:,.2f}")
        print(f"  Required fraction at EUR 5,500 net per additional admission: {cost/value:.2%}")
print("Capacity only: fraction additional x net value per additional case x volume must cover societal investment.")
print("The published cost proxy does not establish the additional volume, net value or cash recovery.")
