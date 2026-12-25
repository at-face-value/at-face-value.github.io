"""Check the NZ hospice valuation input and report Table 1 totals.

MartinJenkins (2024), Sustainable Funding for Hospice Services, pages 35, 39 and 67.
Brännström & Boman (2014), doi:10.1002/ejhf.151, Table 2 and Results.
Python 3 standard library only. Currency NZD.
"""
from decimal import Decimal as D

kccq_start, kccq_end = D("49.5"), D("61.3")
eq_intervention, eq_control = D("57.6"), D("48.5")
relative_kccq = (kccq_end - kccq_start) / kccq_start
relative_eq = (eq_intervention - eq_control) / eq_control
value = 5539 * D("2.4") * 4 / 12
print(f"Relative within-arm KCCQ change: {relative_kccq:.2%}")
print(f"Relative EQ-5D global-rating difference from abstract arm levels: {relative_eq:.2%}")
for sample, start, end in (
    ("six months paired", D("46.9"), D("60.4")),
    ("available follow-ups paired", D("48.2"), D("57.6")),
):
    print(f"Relative EQ-5D global-rating change, {sample}: {(end-start)/start:.2%}")
print(f"Report assumption per patient: NZD {value:,.2f}")
print(f"Report assumption at 10,880 patients: NZD {value*10880:,.2f}")

cost = D("100758000")
savings = D("108525000")
additional = D("51261000")
qol = D("48200000")
print(f"Financial savings / funding: {savings/cost:.5f}")
print(f"All reported benefits / funding: {(savings+additional)/cost:.5f}")
print(f"Remaining benefits / funding, omitting QoL line only: {(savings+additional-qol)/cost:.5f}")
assert round(relative_kccq * 100) == 24
assert round((savings + additional) / cost, 2) == D("1.59")

# Report pp. 38–39, 65–66. Rounded component for sensitivity, Table 1 totals fixed.
visits = D(267-97)*2091/73
line = D('35000000')
print(f"Visits extrapolated: {visits:.2f}; value at 4869 visits: NZD {4869*7235:,}")
for label, total in [('Omitting QoL',savings+additional-qol),('Direct savings',savings)]:
    surplus = total-cost
    retained = 1-surplus/line
    print(f"{label}: surplus NZD {surplus:,}, parity share {retained:.1%}")
    assert total-line+line*retained == cost
print(f"Omitting both lines: {(savings+additional-qol-line)/cost:.5f}")
print(f"Omitting admission component alone: {(savings+additional-line)/cost:.5f}")
