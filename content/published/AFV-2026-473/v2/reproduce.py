from math import exp
for coefficient, printed in ((-.52, .66), (-1.19, .35), (-.55, .58)):
    lower, upper = exp(coefficient - .005), exp(coefficient + .005)
    print(f'Coefficient {coefficient:.2f}, exponentiated {exp(coefficient):.6f}, printed {printed:.2f}, rounding range {lower:.6f} to {upper:.6f}')
