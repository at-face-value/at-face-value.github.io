from decimal import Decimal as D

# Liu et al., BMC Gastroenterology, Table 1, Discussion, Supplementary Table S3.
base = D("63.375")
for value in ("49.81", "56.43"):
    remain = D(value) / base
    print(f"USD {value}: remains {remain:.4%}, reduction {1-remain:.4%}.")
full_cost, cost_at_75, cost_at_50, effect = D(19754), D(4094), D(11565), D("-.13")
linear_at_50 = 2 * cost_at_75 - full_cost
assert abs(-cost_at_50-linear_at_50) <= 1
print(f"Linear price-only diagnostic for 50% price, USD {linear_at_50:,}; printed USD {cost_at_50:,}.")
for threshold in (50000, 100000, 150000):
    nmb = D(threshold)*effect-cost_at_50
    assert nmb < 0
    print(f"USD {threshold:,} threshold: printed-sign net benefit USD {nmb:,.0f}; reversed signs USD {-nmb:,.0f}.")
q_base = full_cost / D("155602.83")
q_half_price = cost_at_50 / D("91099.86")
assert abs(q_base-q_half_price) < D(".00001")
print(f"Implied absolute effects from the two ratios: {q_base:.8f} and {q_half_price:.8f} QALY.")
