water, epidural, equipment = 1210223, 1706694, 40950
water_table = water + 10359 + equipment
epidural_table = epidural + 34762
print(f'Water-immersion component sum EUR: {water_table:,}')
print(f'Component-based displayed difference EUR: {epidural_table - water_table:,}')
print(f'One baseline per cohort, capital once, EUR: {epidural - (water + equipment):,}')
