from decimal import Decimal as D

# Cao et al., version 2 Tables 13-16, 19-20 and sections 3.1.1 and 3.1.3.
discount = D("1.08")
annuity = sum(discount**(-year) for year in range(1, 21))
appraisal = D(13536)
for label, cost, maintenance, described_rate, total, revenue, printed_npv in (
    ("Envelope", "377538.83", "22652.33", ".03", "400191.16", "8718.69", "-314589.78"),
    ("Windows", "122780.96", "7366.86", ".03", "130147.82", "1475.59", "-115660.22"),
    ("Lighting", "1810.10", "108.61", ".02", "1846.30", "4634.41", "43582.61"),
    ("Photovoltaics", "211143.95", "12668.64", ".05", "235237.15", "27791.89", "49052.32"),
):
    cost, maintenance, described_rate, total, revenue, printed_npv = map(
        D, (cost, maintenance, described_rate, total, revenue, printed_npv)
    )
    new_maintenance = cost*described_rate
    rebuilt = revenue*annuity-cost-maintenance
    assert (cost*D(".06")).quantize(D(".01")) == maintenance
    assert abs(rebuilt-printed_npv) < D(".06")
    print(f"{label}: Table 15 O&M RMB {maintenance:,.2f}; formula O&M "
          f"RMB {new_maintenance:,.2f}; excess RMB {maintenance-new_maintenance:,.2f}")
    print(f"  Table 20 reported NPV RMB {printed_npv:,.2f}; rebuilt using Tables 14 and 15 "
          f"RMB {rebuilt:,.2f}; treating Table 16 total as upfront RMB {revenue*annuity-total:,.2f}")
    if label in ("Lighting", "Photovoltaics"):
        print(f"  Table 16 total minus capital, formula O&M and applicable appraisal: RMB "
              f"{total-cost-new_maintenance-(appraisal if label=='Photovoltaics' else 0):.4f}")
    if label == "Photovoltaics":
        print(f"  Explicit year-10 O&M and appraisal upfront: NPV RMB "
              f"{revenue*annuity-cost-appraisal-new_maintenance/discount**10:,.2f}")
