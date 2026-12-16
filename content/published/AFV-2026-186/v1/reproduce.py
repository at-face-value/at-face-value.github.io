"""Check the private aggregate cost arithmetic in EPA final CMAS EIA Table 3-1."""
from decimal import Decimal as D

interest, term = D(".075"), 15
capital, annual_om, printed = D("15.7"), D("4.4"), D("4.71")
crf = interest / (1-(1+interest)**-term)
combined = capital * crf + annual_om
low = D("15.65")*crf + D("4.395")
gross, net = D("7.11"), D("5.69")
print(f"Capital recovery factor: {crf:.9f}")
print(f"Category annualized capital and O&M: USD {combined:.6f}m")
print(f"Gap versus printed category cost: USD {combined-printed:.6f}m")
print(f"Lower endpoint allowing input rounding: USD {low:.6f}m")
print(f"Gross less net private annual cost: USD {gross-net:.2f}m, {(gross-net)/gross:.4%} of gross")
print(f"Four percent off gross would give USD {gross*D('.96'):.4f}m")
assert low > printed + D(".005")
assert (gross-net)/gross > D(".19")
