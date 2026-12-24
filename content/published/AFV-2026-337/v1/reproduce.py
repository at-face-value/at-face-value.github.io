from decimal import Decimal as D
cost=D("32.72")
one=cost*3600/(37*52)
for label, factor in (("One undiscounted year",D(1)),("Ten end-of-year",sum(D("1.07")**-t for t in range(1,11))),
                      ("Years 3-10",sum(D("1.07")**-t for t in range(3,11)))):
    print(f"{label}: {one/factor:.6f} seconds per weekly trip")
cohort=8273842+1433997
total=D(319200000)
print(f"Displayed total / cohort: AUD {total/cohort:.6f}; published per-shopper total AUD {cost*cohort:,.2f}")
assert total-cost*cohort > 1500000
