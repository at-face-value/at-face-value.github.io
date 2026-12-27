"""Check the network-area replacement cost unit from ADB project 45339-002.

Economic and Financial Analysis, Table 2 footnote a and para. 5.
Volumes are kL per household-year. Prices are NRs per kL.
Python 3 standard library only.
"""
from decimal import Decimal as D

volumes = tuple(map(D, ("29.6", "26.6", "59.1", "26.6", "28.1")))
rates = tuple(map(D, ("32", "585.4", "23.6", "1338.1", "0")))
bill = sum(volume * rate for volume, rate in zip(volumes, rates))
quantity = sum(volumes)
published = D("146.4")
print(f"Listed annual quantity: {quantity:.1f} kL per household")
print(f"Listed annual expenditure: NRs {bill:,.2f} per household")
print(f"Weighted cost: NRs {bill/quantity:.2f} or USD {bill/quantity/D('133.6'):.2f} per kL")
print(f"Annual quantity implied by reported cost: {bill/published:.2f} kL")
print(f"Annual expenditure implied by reported cost: NRs {published*quantity:,.2f}")
print(f"Annual expenditure divided by days: NRs {bill/365:.2f} per household-day")
print(f"Excluding zero-priced water: NRs {bill/sum(volumes[:-1]):.2f} per kL")
assert bill / quantity > published * 2

# ADB benefit and cost present values, USD million.
networks = 158.6 + 132.0
for benefits in (networks,317.8):
    print(f'Benefits {benefits:.1f}; net {benefits - 172.8:.1f}; BCR {benefits / 172.8:.5f}')
print(f'One-year timing comparison {networks*1.09:.3f}')
