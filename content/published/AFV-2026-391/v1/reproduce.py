from decimal import Decimal as D
prose,table,low_carbon = map(D, ("16.4","14.4","16.5"))
components = sum(map(D, ("45.8","-15.0","2.3")))
print(f"Prose minus exclusion-table return: {prose-table:.1f} percentage points")
print(f"Components excluding GHG: USD {components:.1f}m; table total USD 33.0m")
print(f"Margins over 6%: prose {prose-6} pp; exclusion table {table-6} pp")
print(f"Low-carbon return is {low_carbon}%, on net value USD 42m.")
