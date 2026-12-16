from decimal import Decimal as D

# College of Policing technical report, Tables 10 and 11.
# Oliver et al. Table 2 is a cost per affected person. Heeks et al. Table E1 is per incident.
count, post, budget = D(401), D("312.78"), D(36244)
incidents_avoided = count-post
person_tariff = D(34015)
print(f"Table 11 avoided incidents: {incidents_avoided:.2f}")
print(f"Number times displayed per-person cost (GBP): {incidents_avoided*person_tariff:,.2f}")
print(f"Table 11 reproduction with that multiplier: {incidents_avoided*person_tariff/budget:.4f}")

total, priced, affected_row = D(812770), D(63), D(22)
priced_rate, source_label_rate = D(5930), D(14050)
uplift = D("15900.77")/(total/priced)
reprice = (total+affected_row*(source_label_rate-priced_rate))/priced
current = total/priced*uplift
hypothetical = reprice*uplift
print(f"Implied same-price uplift factor: {uplift:.6f}")
print(f"Displayed priced-offence average before uplift (GBP): {total/priced:,.2f}")
print(f"If the Table 10 with-injury classification applies: revised average before uplift "
      f"GBP {reprice:,.2f}")
print(f"Implied cost-one ratio, displayed row versus same-uplift conditional reprice: "
      f"{incidents_avoided*current/budget:.4f} versus {incidents_avoided*hypothetical/budget:.4f}")
