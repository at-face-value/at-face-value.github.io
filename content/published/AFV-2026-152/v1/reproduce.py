from decimal import Decimal as D

# Moloney et al., Results section 3.3 and supplement Table S1.
cost, threshold = D("58.95"), D(20000)
rounding_effect, rounding_cost = D(".0005"), D(".005")
for label, effect in (("Main text", D(".004")), ("Supplement", D("-.004"))):
    nmb = threshold*effect-cost
    margin = threshold*rounding_effect+rounding_cost
    print(f"{label}: NMB GBP {nmb:+,.2f} at GBP {threshold:,}/QALY")
    print(f"  NMB range with displayed rounding: GBP {nmb-margin:+,.3f} to {nmb+margin:+,.3f}")
