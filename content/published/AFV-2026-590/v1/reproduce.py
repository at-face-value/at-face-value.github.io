from decimal import Decimal as D
head, gross, cost, inpatient = map(D, ["22200000","21269320.13","5203937.76","16883404"])
remainder = gross - inpatient
print(f"Same-cost ratios: executive {head/cost:.5f} and table {gross/cost:.5f}")
print(f"Difference in reported gross values: USD {head-gross:,.2f}")
print(f"Without inpatient component: gross USD {remainder:,.2f}, ratio {remainder/cost:.6f}, net USD {remainder-cost:,.2f}")
print(f"Share of reported inpatient value to reach break-even: {(cost-remainder)/inpatient:.2%}")
