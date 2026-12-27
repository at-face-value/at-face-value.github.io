legal = 451.87 - 270.09
placement = -321.47 - 747.58 + 69.69
net_cost = legal + placement
print(f'Incremental legal cost USD {legal:,.2f}')
print(f'Placement cost change USD {placement:,.2f}')
print(f'Modeled net saving USD {-net_cost:,.2f}')
print(f'Net saving per incremental legal-aid dollar {-net_cost / legal:.2f}')
print(f'With prose denominator {-net_cost / 199:.2f}')
