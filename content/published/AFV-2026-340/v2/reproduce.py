RATE = 0.031
NOMINAL = (71_483_616, 40_527_990, 122_216_684, -62_525_000)
PUBLISHED = (46_323_356, 26_263_256, 79_199_785, -40_517_926)
CAPEX = 20_915_000
DEFICIT = 2_501_000

def annuity(years):
    return sum((1 + RATE) ** -t for t in range(3, 3 + years))

pv_capex = CAPEX / (1 + RATE) ** 3
annual = tuple(value / 25 for value in NOMINAL)
model = tuple(value * annuity(25) for value in annual)
assert all(abs(left - right) < 1 for left, right in zip(model, PUBLISHED))
assert abs(pv_capex - 19_084_548) < 1
assert DEFICIT * 25 == -NOMINAL[-1]
lower, upper = 0.0, 0.1
for _ in range(60):
    growth = (lower + upper) / 2
    total = DEFICIT * sum((1 + growth) ** k for k in range(20))
    if total < -NOMINAL[-1]:
        lower = growth
    else:
        upper = growth
pv_escalated = sum(DEFICIT * (1 + growth) ** k / (1 + RATE) ** (3+k) for k in range(20))
print(f"25-year mean discount factor: {annuity(25) / 25:.9f}")
for value, published in zip(model, PUBLISHED):
    print(f"Reconstructed PV {value:,.2f}, residual {value-published:+.2f}")
print(f"Capital PV: {pv_capex:,.2f}")
print(f"Published BCR unrounded: {111_268_472 / 19_084_548:.4f}")
print(f"20-year BCR: {sum(annual) * annuity(20) / pv_capex:.4f}")
print(f"Growth matching 20-year nominal loss: {growth:.4%}")
print(f"20-year escalated PV loss: {pv_escalated:,.2f}")
print(f"Escalated PV loss difference: {pv_escalated + PUBLISHED[-1]:+,.2f}")

print(f'Annual loss: {2468000-52000-2785000-857000-1275000:,.0f}')
print(f'Up-front procurement and facilities: {2*5250000+5*1125000+4790000:,.0f}')
for periods in (20,25):
    annuity_factor = sum(1.031**-year for year in range(3,3+periods))
    print(f'{periods} years, report operating loss PV {2501000*annuity_factor:,.2f}; scenario uplift {1000000*annuity_factor:,.2f}')
