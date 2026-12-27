dom = sum((2.5,.5,.5))
dcf = sum((.25,.25,.5,.5))
print(f'Douglas-Charles lines USD {dom:.1f}m; difference from printed subtotal USD {dom-3:.1f}m')
print(f'Summed airports USD {dom+dcf:.1f}m; full project USD {dom+dcf+4.5+2.5+1:.1f}m')
