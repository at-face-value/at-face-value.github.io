from decimal import Decimal as D

# Hu et al., Table 4, statistical analysis and Supplement eSection 2.
rate = D("7.09")
reference_cost, option_cost = D("73543.05"), D("93677.20")
reference_effect, option_effect = D(".455"), D(".736")
increment_cost = option_cost-reference_cost
increment_effect = option_effect-reference_effect
headline_cny = D("71651.76")
headline_usd = D("9069.84")
threshold = D(217341)
print(f"Cost increment CNY {increment_cost:,.2f}; effect increment {increment_effect:.1%}")
print(f"ICER from rounded CNY costs and effects {increment_cost/increment_effect:,.2f}")
print(f"USD values at CNY {rate} per USD: both arms "
      f"{reference_cost/rate:,.2f}, {option_cost/rate:,.2f}; increment {increment_cost/rate:,.2f}")
print(f"Reported CNY ICER converted at stated rate: USD {headline_cny/rate:,.2f}")
print(f"Implied CNY/USD conversion from the published ICER pair: {headline_cny/headline_usd:.6f}")
print(f"Incremental NMB from Table 4 at the source threshold: CNY "
      f"{threshold*increment_effect-increment_cost:,.2f}")
print(f"Printed dollar numerator and printed dollar ICER imply an effect of "
      f"{D('2839.80')/headline_usd:.3%}")
