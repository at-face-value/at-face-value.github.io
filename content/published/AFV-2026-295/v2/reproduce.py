print(1000*4.08,408064*5.15,1000*4.89,408064*9.27)

for cost in (45.85,39.95,32.74,26.18,19.63):
    print(f'Attached comparison {cost-52.40:+.2f}; detached baseline comparison {cost-52.21:+.2f}')
for saving, volume in [(12.26,3197886),(12.26,3179886),(12.45,3197886)]:
    print(f'Annual scenario, CAD {saving*volume:,.2f}')
