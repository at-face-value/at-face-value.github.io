"""Check Lubbock et al., doi:10.3390/en19122870, Appendix A4 and section 4.2."""
from decimal import Decimal as D

rows = [(10692, D("133.65"))] * 2 + [(6660, D("104.06"))] * 9 + [(4500, D("107.99"))] * 6
capital = sum(cost for cost, saving in rows)
annual = sum(saving for cost, saving in rows)
print(f"Appendix A4: {len(rows)} rows; GBP {capital:,} capital and GBP {annual:,.2f}/year")
for years in (10, 20):
    value = annual * sum(D("1.035")**-year for year in range(1, years+1)) - capital
    print(f"{years}-year NPV: GBP {value:,.2f}")
print(f"Prose less A4: GBP {196000-capital:,} capital and GBP {D('3334.50')-annual:,.2f}/year")
assert capital == 108324 and annual == D("1851.78")
