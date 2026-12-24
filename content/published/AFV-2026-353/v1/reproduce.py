from decimal import Decimal as D
rate = D(".07")
one_time = D("139.99") * 616 * 3 * 5
cost_pv = one_time / (1 + rate)
ten_year_factor = sum((1+rate)**-t for t in range(1,11))
annual_finite = cost_pv / ten_year_factor
assert round(cost_pv) == 1_208_886 and round(annual_finite) == 172_118
print(f"One-time USD {one_time}; PV {cost_pv:.2f}; ten-year annual {annual_finite:.2f}")
for label, gross, costs, net in (
    ("R-7 PV", 1_545_804_005, 1_208_886, 1_544_546_064),
    ("R-7 annual", 108_206_280, 172_118, 108_118_224),
    ("R-6 annual", 134_590_089, 172_118, 134_417_917),
):
    print(f"{label} gross minus costs USD {gross-costs:,}; reported net difference {net-gross+costs:+,}")
print(f"Common perpetuity annual cost USD {1_208_886*rate:,.2f}")
print(f"Common perpetuity annual net USD {(1_545_804_005-1_208_886)*rate:,.2f}")
