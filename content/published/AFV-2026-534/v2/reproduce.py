from decimal import Decimal as D
print(f'Spending increase in year-labeled totals PEN {D("4066380.25")-D("3807858.73"):,.2f}')
annual = D('1106054.73')+D('1709110.25')
print(f'Combined adult-control amount from annual rows PEN {annual:,.2f}; difference versus combined column PEN {annual-D("2714962.90"):,.2f}')
print(f'Equipment, machinery, and transport sum PEN {D("40020.83")+D("60181.25"):,.2f}')
