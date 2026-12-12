"""Reproduce Rioux et al. 2023 Table 6 baseline mortality scenarios."""
from decimal import Decimal as D
n = D(23)
life = D('1320304.68')
operating = D('1368375')
medical = D('221726.18')
cost = operating + medical
for p in (D('.08'), D('.10'), D('.45')):
    print(f"mortality={p:.0%}; BCR={n*p*life/cost:.9f}; rounded={n*p*life/cost:.2f}")
print(f"break_even={cost/(n*life):.6%}")
