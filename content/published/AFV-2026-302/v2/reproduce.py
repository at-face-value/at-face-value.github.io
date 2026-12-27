leader_values = {
    'wheat': (5790, 5800, 1.00), 'onion': (11140, 7100, 1.57),
    'oat': (3233, 3600, .96), 'maize': (3188, 7630, .42),
    'pistachio': (12265, 2200, 4.31), 'olive': (2517, 4500, .56),
    'almond': (5457, 5550, .98),
}
print('Tunisia leader EWUE reconstructed and reported',
      {crop: (margin / water, stated)
       for crop, (margin, water, stated) in leader_values.items()})
print('Pistachio leader and oat implied water', 12265 / 4.31, 3233 / .96)
print('Pistachio reported vs reconstructed leader-average contrast using aggregate water',
      4.31 / 3.77 - 1, (12265 / 2200) / (8140 / ((2200 + 1850 + 2400) / 3)) - 1)

for cost,yield_kg,margin in ((3010,6500,3188),(3320,7100,4330)):
    threshold = cost/yield_kg
    print(f'TND/kg {threshold:.6f}; room at common price {1-threshold/1.26:.4%}; margin-implied room {1-cost/(cost+margin):.4%}')
