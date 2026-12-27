rate = .06
factor = sum((1+rate)**-t for t in range(2,26))
for name, capex, recurring, annual, printed_b, printed_c in (('El Prat',14,4.15,14.78,188.88,66.19),('Sant Feliu',1.12,1.52,8.58,109.65,20.47)):
    benefit = annual*factor
    cost = capex/(1+rate)+recurring*factor
    print(f'{name}: stated timing PV benefits EUR {benefit:.3f}m, costs EUR {cost:.3f}m, net EUR {benefit-cost:.3f}m')
    print(f'{name}: published components difference EUR {printed_b-printed_c:.2f}m')
