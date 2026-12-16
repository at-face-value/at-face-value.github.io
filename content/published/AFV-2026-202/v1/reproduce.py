from decimal import Decimal as D

# Buendía et al., Methods and Table 2; displayed NMBs are in thousands of USD.
wtp = D(5180)
expected, shown = [], []
for name, cost, qaly, report in (
    ("FF/UMEC/VI", 38248, "9.82", "266.25"),
    ("BUD/GLY/FOR", 39287, "9.31", "262.57"),
):
    qaly = D(qaly)
    nmb = wtp*qaly-cost
    reported_nmb = 1000*D(report)
    expected.append(nmb)
    shown.append(reported_nmb)
    print(f"{name}: implied NMB USD {nmb:,.2f}; reported USD {reported_nmb:,.2f}")
    print(f"  Difference USD {reported_nmb-nmb:,.2f}; "
          f"WTP implied by displayed NMB and arm outcomes USD {(reported_nmb+cost)/qaly:,.2f}")
print(f"Reported NMB difference: USD {shown[0]-shown[1]:,.2f}")
print(f"Using arm differences: USD {expected[0]-expected[1]:,.2f}")
print(f"Using separately printed increments: USD {wtp*D('.51')+1038:,.2f}")
