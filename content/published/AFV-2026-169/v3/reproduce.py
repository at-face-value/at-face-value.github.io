"""GOV.UK Health-led Employment Trial economic evaluation WMCA sign checks."""
delivery_cost = 6_800_610
figures = {
    "4.4 reference": ((-21_956, -55_838, 92_376), -6_786_028, +6_786_028),
    "E.7 optimistic": ((-16_490, -41_936, 103_879, 1_339_347), -5_415_810, +5_415_810),
    "E.8 pessimistic": ((-24_612, -62_591, 64_790), -6_818_541, +6_818_541),
}
for label, (benefit_terms, pdf, html) in figures.items():
    benefit = sum(benefit_terms)
    print(f"{label}: component benefits {benefit:+,}; net from components {benefit-delivery_cost:+,}; PDF {pdf:+,}; HTML {html:+,}; component BCR {benefit/delivery_cost:.6f}")
print(f"Under NPV=C(BCR-1), Table 4.4 optimistic BCR 0.20 and figure costs imply {delivery_cost*(.20-1):+,.2f}")

# Figure E.4, pooled out-of-work pessimistic components in GBP.
print(f'Net: GBP {7049515-11036181.46:,.2f}; BCR {7049515/11036181.46:.8f}')
