from decimal import Decimal as D
annual_revenue = sum(map(D,("129600","118125","114525")))/3
rounded_base = D("980.4")*123
cost = D(132863)*D("1.07")
for label, base, change in (("5% reconstruction",rounded_base,D(".05")),("18% literal",annual_revenue,D(".18"))):
    amounts = [base*(1+sign*change) for sign in (1,-1)]
    differences = [value-cost for value in amounts]
    print(label, "revenues", amounts, "net incomes", differences)
    if label.startswith("5"):
        assert [round(x) for x in amounts+differences] == [126619,114560,-15545,-27604]
assert annual_revenue*D("1.18") > cost
print(f"Break-even shock {(cost/annual_revenue-1)*100:.4f}%")
print(f"Exact observed spread on rounded-price base, net CFA/ha {rounded_base*D(1080)/D('916.2')-cost:.2f}")
