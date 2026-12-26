factor = sum(1 / 1.07**year for year in range(1, 11))
annual_cost = 101980631 / factor
final_benefit = 14935683 + 142203
print(f'Annualized cost CAD {annual_cost:,.2f}')
print(f'Last year benefit sum CAD {final_benefit:,}; difference vs printed {final_benefit - 15007887:,}')
print(f'Net monetary PV with reporting savings CAD {866403 - 14390291:,}')
print(f'Net monetary PV without displaced filings CAD {-14390291:,}')
