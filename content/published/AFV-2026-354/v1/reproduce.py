cost = 405_359_840
benefit = 86_624_453
base_spend = 26.50
rate = 0.035
def factor(years, start):
    return sum((1+rate)**-t for t in range(start, years+start))

for start in (0, 1):
    for years in (5,7,8):
        threshold = base_spend * cost / (benefit*factor(years,start))
        print(f"First period {start}, {years} payments, threshold GBP {threshold:.6f}")
pv = benefit * (17.50/base_spend) * factor(7,0)
print(f"PV at GBP 17.50 GBP {pv:,.2f}; shortfall GBP {cost-pv:,.2f}")
print(f"Undiscounted seven-payment threshold GBP {base_spend*cost/(benefit*7):.6f}")
print(f"Undiscounted with rounded GVA share GBP {cost/(1_202_381*12*.23*7):.6f}")
assert pv < cost
