from decimal import Decimal as D
cash = [D('512.153'),D('478.720')]
advance = [D('17.751'),D('62.664'),D('12.687')]
adjusted = [amount-(end-start) for amount,start,end in zip(cash,advance,advance[1:])]
for label, totals in (('Cash',cash),('Partial timing adjusted',adjusted)):
    first,last = totals
    print(f'{label} EUR million: {first:.3f} to {last:.3f}; change {last-first:+.3f} ({last/first-1:+.2%})')
print(f'2025 over original allocation: EUR {cash[-1]-D("382.669"):.3f} million')
