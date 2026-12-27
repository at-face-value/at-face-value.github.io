from decimal import Decimal as D
from math import log

# Wu et al., Table 1 footnote c and survivor equation.
utility, discount, years = D(".80"), D(".03"), 16
printed = D("9.83")
factor = (1-(1+discount)**(-years))/discount
implied = utility*factor
print(f"Stated annuity factor: {factor:.8f}")
print(f"Stated survivor formula: {implied:.8f} QALYs")
print(f"Formula minus printed total: {implied-printed:.8f} QALYs")
print(f"Implied utility at the stated term and rate: {printed/factor:.6f}")
term = -log(float(1-printed*discount/utility))/log(float(1+discount))
print(f"Implied horizon at the stated utility and rate: {term:.5f} years")
print(f"Annuity due: {implied*(1+discount):.5f} QALYs")
print(f"Payments delayed one full year: {implied/(1+discount):.5f} QALYs")

# Table 1 and Methods, duration-scaled full-survival reward bounds.
survivor_annuity = 0.8 * (1 - 1.03**-16) / .03
for label, acute in [('Ward', max(.92*10.4,.61*14.2)),('ICU mean',.92*16.4),('ICU generous',50)]:
    print(f'{label}: acute {acute/365:.8f}; generous total {survivor_annuity+acute/365:.8f}')
