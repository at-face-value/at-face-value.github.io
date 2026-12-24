from decimal import Decimal as D
usd,domestic,rate = map(D, ("31.30","14440","119.50"))
low,high=(domestic-5)/(usd+D(".005")),(domestic+5)/(usd-D(".005"))
assert low > rate
print(f"Implied exchange rate BDT per dollar {domestic/usd:.6f}; rounded bounds [{low:.6f}, {high:.6f}]")
print(f"At report rate: BDT total implies USDm {domestic/rate:.6f}; USD total implies BDTm {usd*rate:.6f}")
