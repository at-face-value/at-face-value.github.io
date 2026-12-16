from decimal import Decimal
from math import fsum

# Scottish Government, Financial Solutions for Peatland Restoration (2026),
# Table 4.7 (p. 23). All values in pounds. Row names spell out the groups.
rows = (
    ("Peatland Code", 998_823_097, 3_087_653_809, 1_631_065_964, 1_456_587_845, "3.09"),
    ("Individual Carbon Contracts", 768_253_601, 2_995_666_716, 2_014_571_166, 981_095_550, "3.90"),
    ("Financial Vehicle Fund", 901_662_259, 3_135_272_527, 1_796_998_501, 1_338_274_027, "3.48"),
    ("First Loss Fund", 659_308_191, 2_840_315_370, 1_709_118_132, 1_131_197_237, "4.31"),
)
years = 90           # Sections 4.1 and 4.4
rate = 0.035         # Table 4.6 and Assumption 4
hectares = 175_000   # Section 4.1
factor = fsum(1 / (1 + rate)**year for year in range(1, years + 1))
phased = fsum(min(1, (year - 1) / 5) / (1 + rate)**year for year in range(1, years + 1))

print("Financing option, total cost, total societal benefits, public plus private less total, implied BCR")
for name, costs, benefits, public, private, reported in rows:
    ratio = Decimal(benefits) / Decimal(costs)
    assert ratio.quantize(Decimal("0.01")) == Decimal(reported)
    assert abs(public + private - benefits) <= 1
    print(f"{name}: GBP {costs:,}, GBP {benefits:,}, GBP {public+private-benefits:,}, {ratio:.6f}")

lower = min(row[2] for row in rows)
upper = max(row[2] for row in rows)
assert tuple(f'{bound/10**9:.1f}' for bound in (lower, upper)) == ('2.8', '3.1')
for bound in (lower, upper):
    print(f"Table endpoint GBP {bound:,}")
    print(f"  90-year level annual equivalent at 3.5%: GBP {bound/factor:,.0f}")
    print(f"  Annual flow after 0%, 20%, 40%, 60%, 80% ramp, if assumed for all benefits: GBP {bound/phased:,.0f}")
    print(f"  PV if the full reported amount were paid every year at 3.5%: GBP {bound*factor:,.0f}")
    print(f"  Implied annual amount per hectare if headline read literally at target area: GBP {bound/hectares:,.2f}")
print(f"Level 90-year end-of-year factor: {factor:.9f}")
print(f"Phased 90-year factor: {phased:.9f}")
print("Annualised figures are illustrative transforms, not estimates of the model's yearly flows.")
