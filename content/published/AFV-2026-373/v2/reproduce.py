rows = (
    ("CO2",169303.79,49.85), ("NOx",9.29,141.43), ("PM",43.17,20086.74), ("SO2",22.53,1365.62),
)
values = [kg/1000*price for _,kg,price in rows]
for (name,_,_), val in zip(rows,values):
    print(f"{name}: daily USD {val:,.6f}")
total = sum(values)
assert round(total,2) == 9339.02
print(f"Before rounding sum USD {total:,.6f}; sum using rounded parts {sum(round(v,2) for v in values):,.2f}")
print(f"Implied higher CO2 price USD per tonne {9008.64/(169303.79/1000):.6f}")
for periods in (3,4):
    print(f"Emissions value at {periods} steps USD {total*1.0325**periods:,.2f}")
print(f"Electricity cost with 3 steps USD {352440*1.0325**3:,.2f}")

for riders in (19483,1811,1801):
    print(f'Rider distance at 4.5 km: {riders*4.5:,.2f}')
for riders in (25000,25000-1907,19483+1811+1801):
    print(f'Conditional fuel value: USD {riders*4.5*.05*1.13:,.2f} per day')
