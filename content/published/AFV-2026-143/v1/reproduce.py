"""Gazzard et al. discount rates in Methods and Supplementary Table 3."""
rates = (.015, .035)
for n in (0, 4, 9, 14):
    weights = [(1+rate)**(-n) for rate in rates]
    print(f"Year {1+n}: factor at 1.5% {weights[0]:.8f}; factor at 3.5% {weights[1]:.8f}")
for rate in rates:
    repeat = sum((1+rate)**(-n) for n in range(15))
    print(f"PV of one constant unit annually at {rate:.1%}: {repeat:.8f}")
