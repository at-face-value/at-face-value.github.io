from decimal import Decimal as D

# Zhao et al., Table 3 and Supplemental Table 4, Scenario 13.
base, insured, reference = D(824004), D("594089.10"), D(360776)
effect = D("5.6098")-D("4.3666")
threshold = D(298995)
for name, cost in (("Societal base",base),("Insurance scenario",insured)):
    dc = cost-reference
    print(f"{name}: incremental CNY {dc:,.2f}, QALYs {effect:.4f}, "
          f"ICER CNY {dc/effect:,.2f}, NMB CNY {threshold*effect-dc:,.2f}.")
shift = base-insured
print(f"Difference in recorded costs: CNY {shift:,.2f}.")
assert (insured-reference)/effect < threshold < (base-reference)/effect
assert insured+shift == base
