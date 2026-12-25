from decimal import Decimal as D

lines = [D("4"), D(".30"), D("6.20")]
reported, irrigation, catchment_cost, component_cost = map(D, ("9.20", "17.80", "3.30", "14.90"))
assert sum(lines) - reported == D("1.30")
for label, benefits in zip(("Published subtotal", "All subrows", "First two subrows"), (reported, sum(lines), sum(lines[:2]))):
    print(f"{label}: catchment benefits {benefits:.2f}, NPV {benefits-catchment_cost:.2f}, BCR {benefits/catchment_cost:.4f}, component NPV {irrigation+benefits-component_cost:.2f}")
print(f"Implied last line: {reported-sum(lines[:2]):.2f}; monitored share: {21/153:.4%}")
for share, breakeven, benchmark in zip((5,30,50,80,100), (14,11,8,5,3), (29,26,23,20,17)):
    print(f"Tourism share {share}%: annual component 2 USDm {breakeven} (6% scenario), {benchmark} (17% target)")
