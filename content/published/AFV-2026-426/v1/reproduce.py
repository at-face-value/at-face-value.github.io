from decimal import Decimal as D

surplus, wages, support = map(D, ("5.5", "4.4", "1.9"))
indirect_chart = D("2.4") + D("1.6")
direct_chart = surplus + wages - indirect_chart
assert (indirect_chart, direct_chart) == (D("4"), D("5.9"))
for label, direct in (("Prose", indirect_chart), ("Chart", direct_chart)):
    print(f"{label}: direct/support {direct/support:.6f}; direct less support {direct-support:.1f}; break-even share {support/direct:.6%}; 40% ratio {D('.4')*direct/support:.6f}")
print(f"Total/support {(surplus+wages)/support:.6f}; total less support {surplus+wages-support:.1f}")
