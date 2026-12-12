from decimal import Decimal as D

benefit = D('2409848.68')
baseline = D('1423617.45')
sensitivity = D('1803479.00')
rhe_cost = D('35500')
print(f'Table 8 baseline 18y BIR: {benefit/baseline:.5f} (printed 1.69)')
print(f'Table 14 +GBP50k/dwelling 18y BIR: {benefit/sensitivity:.5f} (printed 1.34)')
print(f'Table 11 18y NPSV/RHE cost, using printed rounded benefit: {(D(2409848)-sensitivity)/rhe_cost:.5f} (printed 17.08)')
print(f'Conditional 18y baseline NPSV/RHE cost: {(benefit-baseline)/rhe_cost:.5f}')
print(f'Investment difference: GBP{sensitivity-baseline:.2f}')
print(f'Conditional ratio difference: {((benefit-baseline)/rhe_cost)-((benefit-sensitivity)/rhe_cost):.5f}')
