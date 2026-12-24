P = 1_502_609
factors = [.90,.81,.73,.66,.59,.53]

def npv(rate, flows):
    return -P + sum(value/(1+rate)**year for year,value in enumerate(flows,1))

for crop, first, later, published, shown_npv in (
    ("Bell pepper", 1_456_200-457_816, 1_456_200-755_653, .119, 1_721_755),
    ("Tomato", 1_427_225-473_824, 1_427_225-779_578, .1186, 1_505_638),
):
    flows = [first]+[later]*5
    l,h = 0,1
    for _ in range(60):
        m = (l+h)/2
        if npv(m,flows)>0:
            l=m
        else:
            h=m
    displayed_npv = sum(f*v for f,v in zip(factors,flows))-P
    assert abs(displayed_npv-shown_npv) < 3 and m > .11
    print(f"{crop}: IRR {m:.6%}, NPV at printed IRR {npv(published,flows):,.2f} WST")
    print(f"NPV with displayed factors {displayed_npv:,.2f}; exact 11% NPV {npv(.11,flows):,.2f}")
    print(f"Mean-flow payback {P/(sum(flows)/6):.6f}; discounted two-year balance {npv(.11,flows[:2]):,.2f}")
