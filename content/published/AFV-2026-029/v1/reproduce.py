"""Printed-value check of DfT/Frontier 2025 Tables 9-11; stdlib only."""
from decimal import Decimal as D

cost = D(210_000_000)  # displayed, rounded reimbursement cost
low_benefit, high_benefit = D(150_000_000), D(189_000_000)
wellby = D(13719)  # one life-satisfaction point for one year
duration = D(10)/D(12)
rows = [
    ("unexpected GBP850 expense", D("1.3"), D(179981), D(532230), D(1081142), D(1433392)),
    ("save next 12 months", D("1.2"), D(194979), D(576583), D(1171238), D(1552841)),
    ("behind energy bills", D("1.4"), D(167125), D(494214), D(1003918), D(1331007)),
]
print("preliminary_BCR_from_printed_totals", low_benefit/cost, high_benefit/cost)
for name, points, n1_hi, n1_lo, n15_hi, n15_lo in rows:
    full = points*wellby*duration
    gap1_hi, gap1_lo = cost-high_benefit, cost-low_benefit
    gap15_hi, gap15_lo = D("1.5")*cost-high_benefit, D("1.5")*cost-low_benefit
    print(name, "full_ten_month_value", full)
    print("  BCR1_full_transition_counts", gap1_hi/full, gap1_lo/full,
          "reported", n1_hi, n1_lo)
    print("  BCR1.5_full_transition_counts", gap15_hi/full, gap15_lo/full,
          "reported", n15_hi, n15_lo)
    print("  count_times_points_BCR1", n1_hi*points, n1_lo*points)
    for endpoint, n1, n15 in (("higher benefits", n1_hi, n15_hi),
                              ("lower benefits", n1_lo, n15_lo)):
        per_person = (cost/D(2))/(n15-n1)
        fraction = per_person/full
        print(" ", endpoint, "implied_value_per_counted_person", per_person,
              "fraction_of_full_transition", fraction,
              "cost_if_full_transition", D(2)*full*(n15-n1))
        assert D("0.007") < fraction < D("0.009")
