"""Terminal 18 rounded-quantity upper bound for published PM2.5 savings."""
quantity, quantum = .0036, .0001
unit_upper = 1_069_000
published_pm = 272_693
upper = (quantity + quantum/2)*unit_upper
print(f"Report-price naive undiscounted multiply: USD {quantity*unit_upper:,.2f}")
print(f"2025 schedule quantity-rounded upper bound: USD {(quantity+quantum/2)*1_004_100:,.2f}")
print(f"Report-price quantity-rounded upper bound: USD {upper:,.2f}; overstatement factor if same scoped quantity at least {published_pm/upper:.5f}")
print(f"Reported PM benefit implies price USD {published_pm/quantity:,.2f}/tonne before restoring discount")
print(f"Implied minimum physical quantity at generous price: {published_pm/unit_upper:.8f} t")
print(f"Alternative annual quantity repeated for all 20 years, undiscounted: USD {upper*20:,.2f}")
benefits, costs = 597_239, 468_432
paving_b, paving_c = 31_753_486, 27_743_984
adjusted = benefits - published_pm + upper
print(f"Component from printed total, original BCR {benefits/costs:.7f}; conditional upper BCR {adjusted/costs:.7f}; conditional upper NPV USD {adjusted-costs:+,.2f}")
print(f"Whole project original BCR {(benefits+paving_b)/(costs+paving_c):.7f}; conditional upper BCR {(adjusted+paving_b)/(costs+paving_c):.7f}")
