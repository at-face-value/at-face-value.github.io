from decimal import Decimal as D
net = D('2987.92')-D('4213.99')
averted = D('.05')-D('.01')
print(f'Incremental displayed cost USD {net:.2f}; modeled readmissions averted per patient {averted:.2f}')
print(f'Cost difference divided by readmissions averted: USD {net/averted:,.2f}')
print(f'Maximum QALYs for one patient alive at utility one: 14 days {14/365:.5f}, one year 1.00')
print(f'Abstract threshold USD 2987.92, Table 3 USD 2486.89; difference USD {D("2987.92")-D("2486.89"):.2f}')
