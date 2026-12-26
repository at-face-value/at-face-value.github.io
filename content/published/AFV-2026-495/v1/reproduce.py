retail, regulated = 49876, 23625
print(f'Rounded basket gap, CLP million: {retail - regulated}')
print(f'Gap as share of reference basket: {(retail - regulated)/retail:.2%}')
