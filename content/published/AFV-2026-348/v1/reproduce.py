import statistics
def midpoint(a, b):
    return statistics.mean((a, b))

published_energy = (0.60, 1.40)
from_inputs = (1.2 * 0.05, 3.0 * 0.10)
annuity = sum(1.08**-t for t in range(1, 21))
savings = (midpoint(*published_energy) - midpoint(*from_inputs)) * 255_500 * annuity
print(f"Electricity from source operands USD/m3: {from_inputs[0]:.2f} to {from_inputs[1]:.2f}")
print(f"Effective tariff lower bounds USD/kWh: {0.60/3:.3f}, {1.40/3:.3f}")
print(f"Scenario 5 PV electricity reduction USDm: {savings/1e6:.6f}")
for name, capital, opex in [(2, (11, 22), (1.1, 3.2)), (5, (9, 20), (1.3, 3.2))]:
    total = midpoint(*capital) + midpoint(*opex)*255_500*annuity/1e6
    print(f"Scenario {name}: OPEX midpoint {midpoint(*opex):.2f}, lifecycle midpoint USDm {total:.4f}")
for scenario, measured in ((4, 58.3), (5, 105)):
    print(f"Scenario {scenario} nitrogen: {100*(1-measured/1256.33):.3f}% removal; {measured/15:.3f} times limit")
