"""Compare the displayed employer-ROI formulas on a one-period example."""

benefit, gross_cost = 90, 100
for subsidy in (0, 20):
    published = (benefit - gross_cost - subsidy) / gross_cost
    net_benefit = benefit - gross_cost + subsidy
    gross_roi = net_benefit / gross_cost
    net_roi = net_benefit / (gross_cost - subsidy)
    print(f"Benefits {benefit}; gross costs {gross_cost}; subsidy {subsidy}")
    print(f"  Published equation: {published:.1%}")
    print(f"  Subsidy offsets gross costs, gross denominator: {gross_roi:.1%}")
    print(f"  Subsidy offsets gross costs, net denominator: {net_roi:.1%}")
    if subsidy:
        assert published < 0 < gross_roi < net_roi
