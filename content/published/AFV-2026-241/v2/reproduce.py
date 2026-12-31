from decimal import Decimal as D

# Narducci et al., model horizon Methods, base-case utility maxima (Table 1),
# and cohort QALYs and costs (Table 2).
patients, years, rate = D(1000), D(15), D(".03")
discounted_years = sum(1/(1+rate)**(D(i)/2) for i in range(30))/2
for name, utility, qalys in (("CCM + OMT","0.791",12731),("OMT","0.682",11237)):
    fixed = patients*years*D(utility)
    loose = patients*(years+D(".5"))*(D(utility)+D(".0005"))
    discount = patients*discounted_years*D(utility)
    print(f"{name}: undiscounted bound {fixed:,.2f}; loose bound {loose:,.2f}; discounted bound {discount:,.2f}; reported {qalys:,}.")
    assert loose < D(qalys)-D(".5")
print(f"ICUR from displayed totals: EUR {D(10506955)/1494:.2f} per QALY.")
full_health_cap = patients*discounted_years
print(f"CCM conventional utility-at-most-one discounted cap: {full_health_cap:,.2f} QALYs.")
assert full_health_cap + patients/2 < 12731
