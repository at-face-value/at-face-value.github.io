from decimal import Decimal as D

# Qian et al., Table 2 and section 3.1.2.
status_qaly, status_cost = D("11.59"), D(266300)
untreated_qaly, untreated_cost = D("10.48"), D(246500)

for label, qaly, cost, expansion in (
    ("Scenario 1", D("11.44"), D(262700), D(".013")),
    ("Scenario 2", D("11.29"), D(259200), D(".027")),
):
    print(label)
    print(f"  Treated-group totals per original treated person: "
          f"{(1+expansion)*qaly:.5f} QALYs, USD {(1+expansion)*cost:,.2f}")
    delta_qaly = qaly-status_qaly + expansion*(qaly-untreated_qaly)
    delta_cost = cost-status_cost + expansion*(cost-untreated_cost)
    print(f"  Common-population changes per original treated person: "
          f"{delta_qaly:+.5f} QALYs, USD {delta_cost:+,.2f}")
    print(f"  Common-population expansion for QALY parity: "
          f"{(status_qaly-qaly)/(qaly-untreated_qaly):.3%}")
    print(f"  Common-population expansion for cost parity: "
          f"{(status_cost-cost)/(cost-untreated_cost):.3%}")
    print(f"  Common-population NMB at USD 100,000/QALY: USD "
          f"{100000*delta_qaly-delta_cost:+,.2f}")
