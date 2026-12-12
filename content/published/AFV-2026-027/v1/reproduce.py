"""Liu et al. 2026, Table 3 first comparisons versus chemotherapy.

All inputs below are printed totals, QALYs, INHBs and WTP thresholds.
The first comparison in each treatment row is used; later pairwise
comparisons in the article are distinct. Python standard library only.
"""
from decimal import Decimal as D

data = {
    "USA": {
        "wtp": D("150000"),
        "chemo": (D("71316.90"), D("1.48")),
        "arms": [
            ("pooled ICI", "294248.60", "2.30", "-1.00"),
            ("nivolumab + chemo", "240635.41", "1.82", "-2.94"),
            ("pembrolizumab + chemo", "328457.09", "2.08", "-2.26"),
            ("nivolumab + ipilimumab", "277593.12", "2.61", "0.09"),
        ],
    },
    "China": {
        "wtp": D("36942"),
        "chemo": (D("9213.12"), D("1.47")),
        "arms": [
            ("pooled ICI", "32808.91", "2.15", "0.89"),
            ("nivolumab + chemo", "24933.12", "1.73", "-1.38"),
            ("pembrolizumab + chemo", "23395.93", "1.96", "0.17"),
            ("nivolumab + ipilimumab", "41584.25", "2.38", "-0.05"),
        ],
    },
}

for country, block in data.items():
    base_cost, base_q = block["chemo"]
    wtp = block["wtp"]
    print(country, "WTP", wtp)
    for name, cost_s, q_s, printed_s in block["arms"]:
        cost, q, printed = D(cost_s), D(q_s), D(printed_s)
        delta_c, delta_q = cost-base_cost, q-base_q
        reconstructed = delta_q-delta_c/wtp
        # Each two-decimal QALY has at most 0.005 rounding error.
        # Their difference has at most 0.010; cents do not affect displayed precision.
        compatible = abs(printed-reconstructed) <= D("0.015")
        print(name, "delta_c", delta_c, "delta_q", delta_q,
              "printed", printed, "reconstructed", round(reconstructed, 6),
              "rounding_compatible", compatible,
              "sign_same", (printed > 0) == (reconstructed > 0))
        assert not compatible
