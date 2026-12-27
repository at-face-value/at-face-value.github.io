planned, actual, price_share = 23868,34606,.65
extra = actual-planned
print(f'Formal cost ratio: {actual/planned:.2%}')
print(f'Ratio deducting stated share of all extra cost: {(actual-price_share*extra)/planned:.2%}')
print(f'Price share to produce 113% on same base: {(actual-1.13*planned)/extra:.2%}')
