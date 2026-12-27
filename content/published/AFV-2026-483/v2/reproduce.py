from math import gamma, pi, sqrt
df = 19
def density(t):
    scale = gamma((df + 1) / 2) / (sqrt(df * pi) * gamma(df / 2))
    return scale * (1 + t * t / df) ** (-(df + 1) / 2)
def two_sided_p(t):
    steps = 2000
    width = t / steps
    integral = density(0) + density(t)
    for step in range(1, steps):
        integral += (4 if step % 2 else 2) * density(step * width)
    return 1 - 2 * integral * width / 3
for description, change, sd in (('Lower', 1076, 6040 - 757), ('Upper', 1076, 6040 + 757), ('Upper with rounding', 1075.5, 6040.5 + 757.5)):
    t = change * sqrt(20) / sd
    print(f'{description} p bound: {two_sided_p(t):.6f}')
