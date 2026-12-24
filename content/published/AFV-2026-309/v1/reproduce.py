"""Verify Table 6 operating coverage and the annualization in Equation 24."""
from decimal import Decimal as D

monthly, annual_printed = D(3185), D("8220.42")
annual_candidate = D("38220.42")
costs = dict(TPS17=D("31153.30"), TPS18=D("34960.10"),
             TPST18=D("37722.00"), TPS19=D("45266.30"))
low, high = (monthly - D("0.50")) * 12, (monthly + D("0.50")) * 12
assert low <= annual_candidate < high
assert annual_printed < low
assert annual_candidate - annual_printed == 30000
print(f"Annual at displayed monthly revenue: {12 * monthly}; rounding interval [{low}, {high})")
print(f"Candidate monthly equivalent: {annual_candidate / 12}")
print(f"Printed annual amount covers {annual_printed / monthly:.4f} months of receipts")
assert sum(annual_printed >= value for value in costs.values()) == 0
assert sum(low >= value for value in costs.values()) == sum(high >= value for value in costs.values()) == 3
for name, value in costs.items():
    print(f"{name}: balance at printed {annual_printed-value:+,.2f}; at candidate {annual_candidate-value:+,.2f}")

