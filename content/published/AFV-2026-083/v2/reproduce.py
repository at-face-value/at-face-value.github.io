"""Reproduce Annex 4 switching value checks for AFV-2026-083.

Run: python release_v1.py
ICR00126, Annex 4, Tables 6 and 9 and paragraphs 49–50, 54–58.
https://documents1.worldbank.org/curated/en/099120324155511959/pdf/BOSIB-0ba8f4a1-76f8-45ef-8403-7fb54b40dbe1.pdf
Amounts in US$ million present value at the report's 6% discount rate.
"""
from decimal import Decimal as D

cost = D("103.83")
base_benefits = D("301.07")
for name, benefit, stated, stated_cost in (
    ("No carbon", base_benefits, D("0.655"), D("1.900")),
    ("Low carbon price", D("314.07"), D("0.160"), D("2.025")),
    ("High carbon price", D("327.04"), D("0.228"), D("2.150")),
):
    switching = 1 - cost / benefit
    n = benefit - cost
    cut_cost = benefit / cost - 1
    stated_npv = benefit * (1 - stated) - cost
    implied_shocked_flow = n / stated
    print(f"{name}: benefits {benefit}, costs {cost}, NPV {n}, BCR {benefit/cost:.6f}")
    print(f"  All-benefit reduction for zero NPV: {switching:.4%}; published {stated:.2%}")
    print(f"  NPV under published reduction: {stated_npv:.5f}")
    print(f"  Cost increase for zero NPV: {cut_cost:.4%}; published {stated_cost:.2%}")
    assert abs(cut_cost - stated_cost) < D("0.001")
    if name == "No carbon":
        assert abs(stated_npv) < D("0.05")
    else:
        carbon = benefit - base_benefits
        print(f"  Carbon-only cut required: {n/carbon:.2%}; NPV removing carbon: {base_benefits-cost}")
        print(f"  Hypothetical benefit stream to be cut at published rate: {implied_shocked_flow:.3f}")

# ICR body and Annex 4 (million USD).
body, annex = (163.21, 176.18), (210.24, 223.22)
for rate_basis, rows in (('body',body),('annex',annex)):
    print(rate_basis, 'relative to no-carbon base', [round(value - 197.24, 2) for value in rows])
print('Annex minus body', [round(a-b, 2) for a,b in zip(annex,body,strict=True)])
