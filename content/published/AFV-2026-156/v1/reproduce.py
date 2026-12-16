from decimal import Decimal as D

# Sekiguchi et al., Methods 2.2 and Tables 1–3.
weight = D(".8")
fit_cost, fit_qaly = D(120219), D("20.3912")
columns = [
    (20, 164884, "20.2856", 129152, "20.3701"),
    (40, 144625, "20.3895", 125100, "20.3909"),
    (60, 133121, "20.4649", 122799, "20.4059"),
    (80, 130661, "20.4995", 116335, "20.4129"),
]
for uptake, cost, qaly, printed_cost, printed_qaly in columns:
    combined_cost = weight*fit_cost + (1-weight)*cost
    combined_qaly = weight*fit_qaly + (1-weight)*D(qaly)
    assert abs(combined_qaly - D(printed_qaly)) <= D(".0001")
    assert (abs(combined_cost-printed_cost) <= 1) == (uptake != 80)
    print(f"{uptake}%: cost {combined_cost:.2f} vs {printed_cost}; QALYs {combined_qaly:.5f} vs {printed_qaly}.")
    if uptake == 80:
        assert D(printed_cost) < fit_cost < combined_cost
        print(f"Conditional ICER using mixed costs and displayed Table 3 effects: "
              f"JPY {(combined_cost-fit_cost)/(D(printed_qaly)-fit_qaly):,.2f} per QALY.")
