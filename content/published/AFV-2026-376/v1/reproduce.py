from decimal import Decimal as D
one,two,three = map(D, ("652.63","1055.26","1457.88"))
averaged = three/3
print(f"Annual costs GBP {one}, {two-one}, {three-two}; average GBP {averaged}")
print(f"Average per pupil-year GBP {three/(3*25):.4f}")
print(f"Published initial rate less average GBP {one-averaged}; three-year extrapolation error GBP {3*one-three}")
