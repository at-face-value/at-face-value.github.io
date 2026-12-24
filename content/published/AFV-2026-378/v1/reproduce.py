users = [1491610,1514767,1537003,1558909,1580728,1601943,1622626,1643061,1662935,1682781,1702728]
pv = [n/1.07**t for t,n in enumerate(users)]
costs = [3336459,6613922]
for label,value in (("0-10",sum(pv)), ("1-10",sum(pv[1:])), ("0-9",sum(pv[:-1]))):
    thresholds = [c/value for c in costs]
    print(f"Years {label}: PV user-years {value:,.2f}; AUD {thresholds[0]:.5f} to {thresholds[1]:.5f}")
for cost in costs:
    t = cost/sum(pv)
    y0 = t*users[0]
    print(f"Cost {cost}: year-zero benefit AUD {y0:,.2f}; later annual mean {(cost-y0)/10:,.2f}")
print(f"Increase when omitting year zero: {sum(pv)/sum(pv[1:])-1:.4%}")
