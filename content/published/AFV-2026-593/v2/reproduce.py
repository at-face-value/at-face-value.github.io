initial = sum([373433,198909,304044,206951,18603])
geographic = sum([439363,240839,136327,315998])
cost, carbon = 10730000000,934199787
print(f"Initial classes {initial:,} ha; geographic classes {geographic:,} ha; difference {geographic-initial:,} ha")
print(f"Conditional cost per geographic hectare Int$ {cost/geographic:,.2f}")
print(f"Implementation cost per modeled tonne Int$ {cost/carbon:.2f}")
