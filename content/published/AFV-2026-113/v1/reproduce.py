from decimal import Decimal as D

# Evaluate (October 2024), Tables 1, 2, 10 and 11 and surrounding text.
threshold = D(50000)
for group, p95 in (("population", 53443), ("female", 57405), ("male", 46360)):
    print(f"Table 11 {group} p95 minus threshold (AUD/QALY): {p95-threshold:+,}")

recurring_qalys = D(3209)
print(f"Table 10 recurring QALYs: {recurring_qalys:,}")
print(f"Page 21 prose excess above Table 10 (QALYs): {D(10257)-recurring_qalys:,}")
print(f"Table 10 value at AUD 50,000 per QALY: {recurring_qalys*threshold:,.0f}")
for coverage, value in ((D(".95"), 152427500), (D(".80"), 128360000)):
    print(f"Recurring QALYs implied by {coverage:.0%} coverage valuation: {value/(coverage*threshold):,.0f}")
print(f"Five times the rounded catch-up row: {5*12824:,}")
print(f"Separate age-50 versus age-65 comparison (QALYs): {1088:,}")

net_economic_cost = D(323580000)
gross_health_value = D(1142667500)
print(f"Table 1 gross health value (AUD): {gross_health_value:,.0f}")
print(f"Table 1 net economic cost (AUD): {net_economic_cost:,.0f}")
print(f"Health value per dollar of net cost: {gross_health_value/net_economic_cost:.2f}")
print(f"Health value less net economic cost (AUD): {gross_health_value-net_economic_cost:,.0f}")
