"""AFV-2026-023: verify Li et al. 2024 Table 3's price series.

The values are displayed USD incremental costs per modelled patient. This
checks the published table, not the unavailable executable TreeAge model.
"""
from decimal import Decimal as D

cost = {
    D("1.0"): D("66472.22"),
    D("0.7"): D("40205.92"),
    D("0.5"): D("22695.06"),
    D("0.3"): D("5184.20"),
    D("0.1"): D("-39882.51"),
}
step_70_50 = cost[D("0.7")] - cost[D("0.5")]
step_50_30 = cost[D("0.5")] - cost[D("0.3")]
assert step_70_50 == step_50_30 == D("17510.86")
series_10 = cost[D("0.3")] - step_50_30
series_100 = cost[D("0.7")] + step_70_50 * D("1.5")
print("20_point_step_USD", step_70_50)
print("full_price_reported_vs_series", cost[D("1.0")], series_100)
print("10_percent_reported_vs_series", cost[D("0.1")], series_10)
print("10_percent_reported_minus_series", cost[D("0.1")] - series_10)
print("both_10_percent_costs_negative", cost[D("0.1")] < 0 and series_10 < 0)
