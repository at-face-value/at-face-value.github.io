from decimal import Decimal as D

# Department of Health and Social Care, final impact assessment, pp. 3 and 29–30.
options = {"mail-out": (223892, 24, 9329), "opportunistic": (57112, 25, 2284),
           "combined": (278166, 34, 8181)}
for option, (cost, qalys, printed) in options.items():
    reconstructed = D(cost) / qalys
    assert abs(reconstructed - printed) <= 1
    print(f"{option}: GBP {cost:,}, {qalys} QALYs, GBP {reconstructed:,.2f}/QALY.")
assert options["opportunistic"][1] == 25 and options["combined"][1] == 34
print(f"Summary mail-out cost less Table 9 cost: GBP {234000-options['mail-out'][0]:,}.")
