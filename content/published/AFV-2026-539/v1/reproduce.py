from math import exp, expm1
hours,wage = 111.82,12.24
for coefficient in (.0402,.0540):
    print(f'Coefficient {coefficient:.4f}: printed-formula numerical result {exp(coefficient)*hours*12:.2f} scaled hours; fixed-hour illustrative annual wage gain EUR {expm1(coefficient)*wage*hours*12:.2f}')
