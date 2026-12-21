from decimal import Decimal

# Heijdra Suasnabar et al., JMIR mHealth and uHealth 2026;14:e79512.
# Final article, Methods/BIA and Results/Budget Impact; Multimedia Appendix 2,
# "Budget impact analyses", national and regional entrant-cohort table.
national = [1917812, 113493, 125002, 90140, 114173]
regional = [8344, 501, 528, 392, 492]
methods_national_five_year = 2177350
methods_regional_five_year = 10256
appendix_national = sum(national)
appendix_regional = sum(regional)
difference = appendix_national - methods_national_five_year
percent = Decimal(difference) / Decimal(methods_national_five_year) * 100
assert appendix_national == 2360620
assert difference == 183270
assert appendix_regional == 10257
print('National cohorts by entry year:', ', '.join(f'{n:,}' for n in national))
print(f'Appendix national modeled entrants: {appendix_national:,}')
print(f'Methods national five-year eligible: {methods_national_five_year:,}')
print(f'Excess appendix entrants: {difference:,} ({percent:.4f}% of Methods count)')
print(f'Later-year new entrants: {sum(national[1:]):,}')
print(f'Regional appendix entrants: {appendix_regional:,}; Methods: {methods_regional_five_year:,}; difference: {appendix_regional-methods_regional_five_year:+,}')
print('Reported national five-year budget impact: EUR 662.2 million; no recalculation inferred.')
