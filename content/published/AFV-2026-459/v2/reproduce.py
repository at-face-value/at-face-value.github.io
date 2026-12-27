benefits = 3311.9
costs = 1261.4
tolls = 580
supplier_receipts = 349
print(f'Reported USD millions net: {benefits - costs:.1f}, ratio: {benefits / costs:.3f}')
print(f'Without toll flows ratio: {(benefits - tolls) / (costs - tolls):.3f}')
print(f'Also removing gross receipts, USD millions net: {benefits - costs - supplier_receipts:.1f}, ratio: {(benefits - tolls - supplier_receipts) / (costs - tolls):.3f}')
