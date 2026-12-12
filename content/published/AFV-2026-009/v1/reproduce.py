"""AFV-2026-009: Table 4 row product and conditional Parkinson's SROI."""
from decimal import Decimal as D

affected = D(79)
proxy = D("1573.40")
other_attribution = D("0.70")
deadweight = D("0.27")
printed_row = D("18146.44")
printed_total = D("20298.77")
investment = D(15725)
displayed_factor_product = affected * proxy * (1 - other_attribution) * (1 - deadweight)
print("Table_4_printed_row", printed_row)
print("Table_4_displayed_factor_product", displayed_factor_product)
print("row_gap", displayed_factor_product - printed_row)
print("printed_total_and_SROI", printed_total, printed_total / investment)
conditional_total = printed_total - printed_row + displayed_factor_product
print("conditional_total_and_SROI", conditional_total, conditional_total / investment)
print("alternative_80_percent_other_attribution_row", affected * proxy * D("0.20") * (1 - deadweight))
