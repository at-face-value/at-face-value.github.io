other_tiers = .02 + .01 + .09
for facility in (.35, .39):
    print(f'Sum from displayed inputs, USD per dose: {facility + other_tiers:.2f}')
for prose, table in zip((893860, 964099), (896035, 966274)):
    print(f'Table less prose, USD: {table - prose:,}')
