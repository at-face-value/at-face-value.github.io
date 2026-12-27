"""AFV-2026-006: appendix rate denominator and fixed-input workbook scenario.

Workbook macros are not executed. The benefit, cost and quantity inputs were
read from the public ROI3 workbook pinned in the private source record.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 30
hospital_rate = D("0.031")  # hospitalisations / person-year
episode_rate = D("0.29")  # IRID episodes / person-year
hospital_cost = D(14361)
other_cost = D(482)
share = hospital_rate / episode_rate
published_weighted = hospital_rate * hospital_cost + (1 - hospital_rate) * other_cost
conditional_weighted = share * hospital_cost + (1 - share) * other_cost
print("hospital_share_from_rates", share)
print("weighted_cost_at_3.1_percent_share", published_weighted)
print("weighted_cost_at_rate_ratio_share", conditional_weighted)
print("unit_cost_difference", conditional_weighted - published_weighted)

irid_episodes_avoided = D(72984) * D("0.85") * episode_rate * D("0.43") / D("0.57")
base_benefits = D("80638082.1750")
programme_cost = D("39987147.294595823")
published_workbook_unit_cost = D(912)
print("base_HIV_HCV_BCR", base_benefits / programme_cost)
print("IRID_BCR_at_workbook_cost", (base_benefits + irid_episodes_avoided * published_workbook_unit_cost) / programme_cost)
print("conditional_IRID_BCR_at_rate_ratio_cost", (base_benefits + irid_episodes_avoided * conditional_weighted) / programme_cost)

rounded_share = D("0.11")
printed = D(13809) * rounded_share
updated = hospital_cost * rounded_share
assert printed == D("1518.99") and printed != D(1867)
assert updated == D("1579.71") and round(updated) == 1580
print("printed_product_2023_AUD", printed, "reported", 1867)
print("rounded_share_2024_AUD", updated)
print("full_share_2024_AUD", hospital_cost * share)

# Workbook Output!C9, C10, C12 and C14. The 0.29 input is sourced
# to the preceding-month respondent proportion in National IDRS Table 23.
print(f'Supplementary modelled episodes avoided: {irid_episodes_avoided:.5f}')
print(f'Supplementary modelled additional benefits: AUD {irid_episodes_avoided * published_workbook_unit_cost:.2f}')
