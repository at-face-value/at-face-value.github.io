traditional, scene, urgent, failed = 2769, 764, 1384, 3236
extra = failed-traditional
print('Additional cost of one failed alternative, USD', extra)
for label, cost in [('On-scene',scene),('Urgent care',urgent)]:
    print(f'{label}: savings USD {traditional-cost}; equivalent failed-attempt increments {(traditional-cost)/extra:.2f}')
