from decimal import Decimal as D
control, reported, gap, cost = map(D,('0.00529','0.0356','0.00173','20.9'))
print(f'Intervention risk implied by printed difference: {control-gap}')
print(f'Risk difference if printed intervention value were literal: {control-reported}')
print(f'Unaligned household cost divided by reported probability change: USD {cost/gap:,.2f}')
print(f'Nine-month linear illustration: {(64/23968)*(12/9):.5f} intervention and {(24/6049)*(12/9):.5f} control')
