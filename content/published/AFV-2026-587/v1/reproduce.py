from decimal import Decimal as D
published = 867188
other, commissioned, grant = 4258,99995,949000
rows = [('6.51',185),('7.57',472),('7.57',593),('10.38',267),('10.38',347)]
illustrative = sum(D(rate)*n*56 for rate,n in rows)
print(f'Published costs GBP {published+other+commissioned:,}, net after grant GBP {published+other+commissioned-grant:,}')
print(f'Conditional direct budget GBP {illustrative:,.2f}; gap GBP {illustrative-published:,.2f}')
