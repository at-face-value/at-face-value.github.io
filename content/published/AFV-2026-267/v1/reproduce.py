for site, process, combustion, total in [(2, .91, .43, 1.18), (3, 1.31, .61, 1.70), (11, .90, .42, 1.16), (12, 3.86, 1.71, 5.02)]:
    component_sum = process + combustion
    print(site, component_sum, total, .85 * component_sum, .85 * total, component_sum > 1.2, total > 1.2)
