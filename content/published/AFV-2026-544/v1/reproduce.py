active = 245542+206692
potential = 1394460+432207
implied = .235*potential
print(f'Displayed households {active:,}/{potential:,} = {active/potential:.2%}')
print(f'At 23.5 percent on same denominator: {implied:,.0f}; count gap {active-implied:,.0f}')
print(f'Separate amount comparison: {694/2392:.2%}')
