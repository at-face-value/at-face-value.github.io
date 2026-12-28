from decimal import Decimal as D
saving = D('.158')
for net in map(D,('0.103','0.155','0.109')):
    print(f'Base EUR {net:.3f} per cubic metre; without nutrient-saving line EUR {net-saving:.3f}')
