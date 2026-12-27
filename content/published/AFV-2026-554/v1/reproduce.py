from decimal import Decimal as D
hours = D('-94.1')-D('-80.1')
transfers = D('305.5')-D('-1070.1')
print(f'In-kind minus mixed, hours {hours}; published equality test p=.94')
print(f'In-kind minus mixed, transfers in RMB {transfers}; published equality test p=.02')
