from statistics import mean
branches = [
    ((1105.2,568.1,1829.6),(1176.7,1158.6),(805.9,1529.4)),
    ((1077.6,544.2,1784.5),(1150.1,1120.8),(776.2,1494.7)),
]
for number,(scenarios,capex,vcr) in enumerate(branches,1):
    assert abs(mean(capex)-mean(vcr))<.001 and abs(mean(capex)-mean(scenarios))<.1
    print(f"Option {number}: weighted {mean(scenarios):.6f}; capex midpoint {mean(capex):.2f}; VCR midpoint {mean(vcr):.2f}; central gap {mean(capex)-scenarios[0]:.2f} AUDm")
assert all(a>b for a_series,b_series in zip(*branches) for a,b in zip(a_series,b_series))
print(f"Weighted published margin AUD {1167.6-1135.4:.1f}m")
