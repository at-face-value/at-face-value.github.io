"""Greek radiotherapy Table 3 reported and parameter-implied moments."""
from math import sqrt

# Listed cost mean/SD, effectiveness mean/SD, gamma shape/scale, beta alpha/beta.
rows = {
    "Comparator": (6652.07, 1883.88, .4287, .1342, 12.4683, 533.5187, 5.4013, 7.1979),
    "2D": (2787.00, 1518.14, .1394, .4448, 3.3702, 826.9652, .0325, .2028),
    "3D-CRT": (5365.88, 1489.98, .5230, .7524, 12.9694, 413.7343, .2790, 1.7210),
    "IMRT": (5317.05, 1941.41, .3820, .2543, 7.5008, 708.8649, 1.0131, 1.6389),
    "VMAT": (9024.23, 2330.96, .4956, .2004, 14.9883, 602.0868, 2.5896, 2.6356),
}
for name, (cost, cost_sd, effect, effect_sd, shape, scale, alpha, beta) in rows.items():
    implied_cost = shape * scale
    implied_effect = alpha / (alpha + beta)
    max_sd = sqrt(effect * (1 - effect))
    implied_effect_sd = sqrt(implied_effect * (1 - implied_effect) / (alpha + beta + 1))
    print(f"{name}: cost {cost:.2f}/{cost_sd:.2f} -> {implied_cost:.4f}/{sqrt(shape)*scale:.4f}")
    print(f"  effect {effect:.4f}/{effect_sd:.4f} -> {implied_effect:.6f}/{implied_effect_sd:.6f}, SD bound {max_sd:.6f}")
    print(f"  monetary value change at EUR 30000 with fixed cost: {30000*(implied_effect-effect):.2f}")
