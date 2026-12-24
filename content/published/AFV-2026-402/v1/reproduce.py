def payment(rate, years):
    return rate/(1-(1+rate)**-years)
def flows(cohorts):
    cash = [0.0]*17
    for start,principal in enumerate(cohorts):
        cash[start] -= .170
        for year in range(start+1,start+13):
            cash[year] += principal*(payment(.13,12)-payment(.095,12))
    return cash
def npv(cash, rate):
    return sum(value/(1+rate)**year for year,value in enumerate(cash))
def irr(cash):
    low,high = .0,1.0
    for _ in range(100):
        middle = (low+high)/2
        if npv(cash,middle) > 0:
            low = middle
        else:
            high = middle
    return (low+high)/2
cohorts = [1.34,3.66,5,3.99,8.01]
base = flows(cohorts)
later = flows([*cohorts[:-1],cohorts[-1]+1])
assert round(sum(cohorts),2) == 22
assert round(npv(base,.10),2) == 2.33 and round(irr(base)*100,1) == 50.6
for name,cash in (("Earlier cohort",base),("Extra final-cohort principal",later)):
    print(f"{name}: KESbn at 10% {npv(cash,.10):.6f}; IRR {irr(cash):.6%}")
for rate in (.10,.12,.15):
    print(f"Earlier cohort at {rate:.0%}: USDm {npv(base,rate)*1000/170:.6f}")
