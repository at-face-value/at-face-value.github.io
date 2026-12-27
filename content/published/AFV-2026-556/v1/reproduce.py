for label,numer,denom in [('Screened/enrolled',8023,10362),('Screened/consented',8023,8497),('Diagnosed/referred',54,124),('Diagnosed/attended',54,94),('Later referred/initial failures',387,809),('Later referred/retested',387,697)]:
    print(f'{label}: {numer/denom:.2%}')
print(f'Earlier combined screening, provider USD per child: {45182.03/8023:.2f}')
