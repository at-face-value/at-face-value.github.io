from decimal import Decimal as D
admission = D('4392.45')
for label,cost in zip(('Total','Intermediate','High'),map(D,('3091.19','1049.30','1143.74'))):
    print(f'{label}: EUR {admission-cost:.2f} using table sign, EUR {cost-admission:.2f} following footnote')
print(f'Crude observed readmission gap: {(61/303-47/286)*100:.2f} percentage points')
