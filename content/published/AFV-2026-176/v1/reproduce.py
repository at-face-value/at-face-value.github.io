from decimal import Decimal as D

# ADB project 53417-002 Economic Analysis, paragraphs 4, 8 and 9.
willingness = D("18.6")
alternative_cost = sum(map(D, ("14.3", "5.9", ".24")))
tariff = D("16.8")
reported_annual = D(1300000)
maximum_households = 1673
capacity = 200
print(f"Mean of published alternative-source household costs and tariff (AUD/month): "
      f"{(alternative_cost+tariff)/2:.2f}")
for households in (1112, maximum_households):
    annual = willingness*12*households
    print(f"{households:,} households at the stated monthly value (AUD/year): {annual:,.2f}")
print(f"Households implied by the reported annual benefit: "
      f"{reported_annual/(willingness*12):,.2f}")
print(f"Annual result at full new capacity if AUD 18.6 were per cubic metre (AUD/year): "
      f"{willingness*capacity*365:,.2f}")
print(f"Per-cubic-metre value needed at full new capacity for reported annual benefit (AUD): "
      f"{reported_annual/(capacity*365):.2f}")
