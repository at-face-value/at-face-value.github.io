from math import expm1
for coefficient in (2.194, -2.063, 1.234, .590):
    print(f'Log coefficient {coefficient:.3f}, fitted transformed contrast {expm1(coefficient):.2%}')
