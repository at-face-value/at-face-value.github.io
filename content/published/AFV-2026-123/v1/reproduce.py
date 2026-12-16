from decimal import Decimal as D

# Inside Policy report pp. 63-64 and Appendix Tables G.1, G.2, G.7.
for source, rows in (
    ("Summary", [("Base","8280345","16119216"),
                 ("Expansion","13319923","24178944"),
                 ("Expansion with added costs","36167286","36194720")]),
    ("Appendix", [("Base","11271364.06","22560808.75"),
                  ("Expansion","17378451.22","36167286.19"),
                  ("Expansion with added costs","36194720.95","36167286.19")]),
):
    net = {}
    for label, cost, benefit in rows:
        cost, benefit = D(cost), D(benefit)
        net[label] = benefit-cost
        print(f"{source}, {label}: net AUD {net[label]:+,.2f}; BCR {benefit/cost:.6f}")
    print(f"{source}: expansion minus base net AUD {net['Expansion']-net['Base']:,.2f}")

years = {
    "Base costs":([917534,1925099,1927728,1923589,925611,925785,925141,925662,925683],"11271364.06"),
    "Base benefits":([2160000,2160000,2280000,2400000,2520000,2640000,2760000,2880000,2880000],"22560808.75"),
    "Expansion costs":([1100516,2182772,2288983,2428506,1559692,1710449,1879025,2059221,2259022],"17378451.22"),
    "Expansion benefits":([3120000,3480000,3600000,3960000,4200000,4200000,4560000,4560000,4680000],"36167286.19"),
    "Expansion plus added costs":([3000516,4130272,4285171,4474598,3656936,3860124,4082442,4317724,4573988],"36194720.95"),
}
for name, (series, shown) in years.items():
    print(f"{name}: appendix NPV minus displayed annual amounts summed "
          f"(AUD) {D(shown)-sum(series):+,.2f}")
from math import isclose

def implied_annual_rate(cashflows, target):
    low, high = 0.0, 0.30
    for _ in range(60):
        midpoint = (low+high)/2
        value = sum(flow/(1+midpoint)**year for year, flow in enumerate(cashflows))
        if value > target:
            low = midpoint
        else:
            high = midpoint
    value = sum(flow/(1+high)**year for year, flow in enumerate(cashflows))
    assert isclose(value, target)
    return high

for name, summary in (("Base costs",8280345),("Base benefits",16119216),
                      ("Expansion costs",13319923),("Expansion benefits",24178944)):
    series, appendix = years[name]
    print(f"{name}: common time-zero convention, implied annual rate for appendix "
          f"{implied_annual_rate(series,float(appendix)):.4%}; summary "
          f"{implied_annual_rate(series,summary):.4%}")
