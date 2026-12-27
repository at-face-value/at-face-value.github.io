from decimal import Decimal as D
for item,home,hospital in [("Antenatal means",3115,5889),("Total means",18691,26084),("Total medians",11946,15125)]:
    print(f"{item}: difference EUR {hospital-home:,}; reduction {1-home/hospital:.2%}")
cohort=D("170000")*D(".2")
print(f"Conditional national costs EUR {cohort*1641:,.0f} to {cohort*3933:,.0f}")
