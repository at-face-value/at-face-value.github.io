"""Reproduce the four CBA scenarios in World Bank ICR00703, Table 2."""
from math import fsum


def present_value(cash_flows, rate):
    return fsum(amount / (1 + rate) ** year
                for year, amount in enumerate(cash_flows))


def internal_rate_of_return(cash_flows):
    low, high = 0.0, 1.0
    assert present_value(cash_flows, low) > 0
    assert present_value(cash_flows, high) < 0
    for _ in range(60):
        midpoint = (low + high) / 2
        if present_value(cash_flows, midpoint) > 0:
            low = midpoint
        else:
            high = midpoint
    return (low + high) / 2


# All dollar amounts are US$ millions; the 10 annual flows start in year 1.
scenarios = [
    ("Baseline", 12.3, 5.0, 0.05, (26.08, 3.08, 32.28)),
    ("Benefits +15%", 12.3, 5.0 * 1.15, 0.05, (31.87, 3.54, 38.48)),
    ("Costs +15%", 12.3 * 1.15, 5.0, 0.05, (24.23, 2.69, 26.79)),
    ("Discount rate 15%", 12.3, 5.0, 0.15, (12.64, 2.02, 20.78)),
]

print(f"{'Scenario':18} {'NPV US$m':>9} {'BCR':>6} {'Ordinary IRR':>13} {'Discounted-flow IRR':>21}")
ordinary_rates = []
for label, capital, annual_benefit, discount, reported in scenarios:
    costs = [capital] + [0.03] * 10
    benefits = [0.0] + [annual_benefit] * 10
    net_flows = [benefit - cost for benefit, cost in zip(benefits, costs)]
    pv_benefits = present_value(benefits, discount)
    pv_costs = present_value(costs, discount)
    npv = pv_benefits - pv_costs
    bcr = pv_benefits / pv_costs
    ordinary = internal_rate_of_return(net_flows)
    discounted_net = [flow / (1 + discount) ** year
                      for year, flow in enumerate(net_flows)]
    adjusted = internal_rate_of_return(discounted_net)
    assert abs(adjusted - ((1 + ordinary) / (1 + discount) - 1)) < 1e-12
    assert (round(npv, 2), round(bcr, 2), round(100 * adjusted, 2)) == reported
    ordinary_rates.append(ordinary)
    print(f"{label:18} {npv:9.2f} {bcr:6.2f} {ordinary:12.2%} {adjusted:20.2%}")
assert ordinary_rates[0] == ordinary_rates[-1]
