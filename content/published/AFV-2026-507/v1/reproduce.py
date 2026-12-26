for bill, share in ((10.8,.09),(20.9,.14)):
    print(f'Implied budget range with rounding: RWF {(bill-.05)/(share+.005):.2f}bn to {(bill+.05)/(share-.005):.2f}bn')
budget = 27.357/.1878
print(f'2022/23 provisional Table 5 budget: RWF {budget:.2f}bn')
print(f'Illustrative endpoint shares: {10.8/budget:.2%} and {20.9/budget:.2%}')
