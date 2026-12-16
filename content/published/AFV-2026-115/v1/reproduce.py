from decimal import Decimal as D

# Waldmann et al., main cost table and Results (IHT minus inpatient treatment).
effect = D("-.042")
for label, values in (
    ("statutory insurance", ("25143.65", "23094.62")),
    ("direct", ("26729.65", "25115.43")),
    ("indirect", ("3048.25", "3220.30")),
    ("total societal", ("29777.89", "28335.73")),
):
    control, intervention = map(D, values)
    difference = intervention-control
    print(f"{label}: arm-mean difference (EUR) {difference:,.2f}")
    if label != "indirect":
        print(f"  ratio at printed effect (EUR/QALY): {difference/effect:,.2f}")
        print(f"  NMB at EUR 25,000 and EUR 50,000: "
              f"{25000*effect-difference:,.2f}, {50000*effect-difference:,.2f}")

direct_difference, indirect_printed = D("-1614.22"), D("172.06")
print(f"Main cost table displayed direct and indirect differences summed: {direct_difference+indirect_printed:,.2f}")
print(f"Percentage at EUR 25,000 and EUR 50,000, respectively")
print("Abstract: statutory 60, 44; societal 67, 50")
print("Results (statutory) and Discussion (societal): statutory 67, 50; societal 60, 44")
