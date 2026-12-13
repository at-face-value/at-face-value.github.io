"""Reconstruct displayed Project Lifeline ROI and a conditional population comparison.

Inputs are from Saha et al. (2026), Tables 1–2 and Methods, and the cited
HTAIn Project Lifeline report, Methods/Table 1 and Table 6. No source files
or unpublished data are required. Python standard library only.
"""
from decimal import Decimal as D

screens = D(12105)
modeled_adults = D(1836)
modeled_lys_per_person = D('2.9')
printed_benefit_usd = D(78799352)
printed_cost_usd = D(20169)
printed_gdp_value_usd = D('2235.35')

all_screen_lys = screens * modeled_lys_per_person
adult_lys_if_uniform = modeled_adults * modeled_lys_per_person
printed_roi = printed_benefit_usd / printed_cost_usd - 1
conditional_benefit_usd = adult_lys_if_uniform * printed_gdp_value_usd
conditional_roi = conditional_benefit_usd / printed_cost_usd - 1

print(f'All-screen count: {screens}')
print(f'Modeled high-risk adult count: {modeled_adults}')
print(f'Population ratio (all/adult): {screens / modeled_adults:.6f}')
print(f'Table 2 life-years, 12105 x 2.9: {all_screen_lys}')
print(f'Published ROI from printed benefit and cost: {printed_roi:.6f}:1')
print(f'Conditional adult life-years, 1836 x 2.9: {adult_lys_if_uniform}')
print(f'Conditional adult benefit at stated GDP value: USD {conditional_benefit_usd:.2f}')
print(f'Conditional adult ROI holding printed cost: {conditional_roi:.6f}:1')
print(f'All-screen life-years x stated GDP value: USD {all_screen_lys * printed_gdp_value_usd:.2f}')
print(f'Printed benefit less displayed-input product: USD {printed_benefit_usd - all_screen_lys * printed_gdp_value_usd:.2f}')

assert all_screen_lys == D('35104.5')
assert adult_lys_if_uniform == D('5324.4')
assert D(3905) < printed_roi < D(3907)
assert D(588) < conditional_roi < D(590)
