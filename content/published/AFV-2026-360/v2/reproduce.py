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

for crop, base_npv, shocks in (('pepper', 1721755, (292076,438120)),('tomato', 1505638, (301462,452194))):
    print(crop, 'fixed-establishment NPVs', [base_npv-change for change in shocks])
print('Extra establishment-scale residual',1859752-1502609,1859756-1502609)

for crop, first, later in (("Bell pepper", 457816, 755653), ("Tomato", 473824, 779578)):
    operating_pv = sum(factor * cost for factor, cost in zip(factors, [first] + [later] * 5, strict=True))
    print(f"{crop}: total operating cost PV = {operating_pv:,.2f}; shocks = {operating_pv*.1:,.2f}, {operating_pv*.15:,.2f}")
