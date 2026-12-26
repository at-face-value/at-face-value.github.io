delta = sum((-24, 32, -.05))
band = .5 + .5 + .005
print(f"Modeled monthly public cost change EUR {delta:.2f} million")
print(f"Rounding interval EUR {delta - band:.3f} to {delta + band:.3f} million")
print(f"Monthly modeled patient compensating variation EUR {sum((-129, -40, .89)):.2f} million")
