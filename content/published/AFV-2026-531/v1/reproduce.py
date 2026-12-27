sales_before, margin_before = 365, .069
sales_after = sales_before*1.69077
for label, margin in (('Relative calculation',margin_before*1.13203),('Percentage-point calculation',margin_before+.13203)):
    weekly = (sales_after*margin-sales_before*margin_before)*.5
    annual = weekly*35.9*4*6
    print(f'{label}: margin {margin:.3%}; market USD {annual:,.0f} before equipment O&M; USD {annual-162*12:,.0f} to {annual-142*12:,.0f} after')
