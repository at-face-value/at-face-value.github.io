combined=(65704,85)
for label,cost,cases in (('Any symptom',48939,77),('Cough only',40740,34)):
    print(f'{label}: additional USD {combined[0]-cost:,} for {combined[1]-cases} cases; USD {(combined[0]-cost)/(combined[1]-cases):,.2f} per case')
