"""Check two economic claims from Löser et al. (2026).

doi:10.1007/s00066-025-02484-y, Tables 3 and 4, electronic Table 7,
and the equipment investment equation (page 326). Python 3 standard library.
"""
from decimal import Decimal as D

table3 = {28: D("5371.14"), 30: D("5815.24")}
supplement = {28: D("5815.24"), 30: D("5371.14")}
patients = {28: D(1870) * 60 / 280, 30: D(374)}
for schedule in (28, 30):
    printed = patients[schedule] * table3[schedule]
    using_supplement = patients[schedule] * supplement[schedule]
    print(f"{schedule}: EUR {printed:,.2f} under Table 3; EUR {using_supplement:,.2f} using Table 7 rates")
assert patients[28] * table3[28] < patients[30] * table3[30]
assert patients[28] * supplement[28] > patients[30] * supplement[30]

printed_denominator = D("16264887")
ten_year_gap = D("56915418.72") - D("40168093.58")
investment = D("50000")
print(f"Table 4 cumulative difference: EUR {ten_year_gap:,.2f}")
print(f"Table 4 average annual difference: EUR {ten_year_gap/10:,.2f}")
for label, annual in (
    ("Printed equation", printed_denominator),
    ("Printed denominator divided by ten", printed_denominator / 10),
    ("Table 4 gap annualised", ten_year_gap / 10),
):
    days = investment / annual * 365
    print(f"{label}: {days:.2f} days")
assert investment / printed_denominator * 365 < 7 < investment / (ten_year_gap / 10) * 365
