from decimal import Decimal as D
base,cost,loss,combined = map(D,("33.91","27.65","27.78","21.51"))
alternative = cost+loss-base
assert cost-combined == D("6.14") and abs(alternative-combined) <= D(".02")
print(f"Cost alone {cost}, combined printed {combined}, alternative combined {alternative} USDm")
print(f"Reported EIRR margin above 9%: {13.8-9:.1f} percentage points")
