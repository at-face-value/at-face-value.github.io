base, ben_stress, cost_stress = 61_416_976, 73_793_775, 55_181_875
reported = (113_178_091, 28_356_033)
implied = ((ben_stress-base)*10, (base-cost_stress)*10)
assert abs(implied[0]-implied[1]-base) < 10
for name, (benefits,costs) in (("Table 4.5",reported), ("Table 4.6 inferred",implied)):
    net = benefits-costs
    print(f"{name}: USD {benefits:,} benefits, {costs:,} costs, {net:,} net")
    print(f"BCR {benefits/costs:.5f}; benefit reduction {net/benefits:.4%}; cost increase {net/costs:.4%}")
print(f"Table 4.5 residual USD {reported[0]-reported[1]-base:,}")
print(f"Table 4.6 residual USD {implied[0]-implied[1]-base:,}")
print(f"Annex less main-text net USD {base-57_290_000:,}; EIRR gap {13.81-13.46:.2f} percentage points")
