"""AFV-2026-041: reproduce printed German osteoporosis CEA sensitivity claims.

Inputs are transcribed from Reginster et al. 2025, Results/Fig. 2A, final
publisher article DOI 10.1007/s40520-025-03048-x. No source file is needed.
"""
from decimal import Decimal as D


def ratio(cost_change, qaly_change):
    return D(cost_change) / D(qaly_change)


base_cost, base_qaly, base_icer = D(39), D("0.0029"), D(13340)
half_cost, half_qaly, half_figure_icer = D(-18), D("0.048"), D(-3700)
full_cost, full_qaly, full_figure_icer = D(-81), D("0.0061"), D(-13425)

print(f"Base case: rounded cost/QALY = {ratio(base_cost, base_qaly):.1f}; published ICER = {base_icer}")
print(f"50% lower non-persistence: prose cost/QALY = {ratio(half_cost, half_qaly):.1f}; Figure 2A = {half_figure_icer}")
print(f"QALY implied by figure and prose cost = {half_cost / half_figure_icer:.6f}")
print(f"Figure/prose ratio magnitude = {abs(half_figure_icer / ratio(half_cost, half_qaly)):.3f}")
print(f"Full adherence: prose cost/QALY = {ratio(full_cost, full_qaly):.1f}; Figure 2A = {full_figure_icer}")

# If the EUR 18 saving is nearest-euro rounded and 0.048 QALY is nearest
# 0.001 rounded, no rounding can produce a 3,700-EUR-per-QALY quotient.
lowest_quotient_magnitude = D("17.5") / D("0.0485")
highest_quotient_magnitude = D("18.5") / D("0.0475")
print(f"50% scenario rounded-operand quotient magnitude bound: {lowest_quotient_magnitude:.1f} to {highest_quotient_magnitude:.1f}")
assert highest_quotient_magnitude < 400
