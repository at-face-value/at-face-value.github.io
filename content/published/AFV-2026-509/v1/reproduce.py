reported_road, rail = 4.556,1.080
sum_road = sum((1.571,.530,.197,.968,.277,.797,.196))
activity = 8.73e9
print(f'Printed road total less rail: {reported_road-rail:.3f} euro cents per tonne-km')
print(f'Road category sum less rail: {sum_road-rail:.3f} euro cents per tonne-km')
print(f'Aggregate difference between those comparisons: EUR {(reported_road-sum_road)/100*activity:,.0f}')
print(f'Conditional avoided CO2e: {4.30e9*.15*50/1e6:,.0f} tonnes')
