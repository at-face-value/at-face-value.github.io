"""AFV-2026-024: verify UK Home Office 2026 Tables 42 and 47."""
from decimal import Decimal as D

year_2024 = D(5315000)
year_2025 = D(1891000)
reported_total = D(7026000)
benefits = D(10890000)
annual_sum = year_2024 + year_2025
print("Table_42_year_sum", annual_sum)
print("Table_42_printed_total", reported_total)
print("year_sum_minus_total", annual_sum - reported_total)
print("Table_47_printed_total_NPV_BCR", benefits - reported_total, benefits / reported_total)
print("conditional_if_annual_costs_correct_NPV_BCR", benefits - annual_sum, benefits / annual_sum)
print("conditional_if_total_and_second_year_correct_first_year", reported_total - year_2025)
