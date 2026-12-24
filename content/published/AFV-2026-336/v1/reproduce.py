from decimal import Decimal as D
for benefit in map(D,(613,677)):
    cost=D(412)
    print(f"Benefit GBP {benefit}m: NPV {benefit-cost}m; BCR {benefit/cost:.6f}; NPV at +30% cost {benefit-D('1.30')*cost}m")
    low,high=(benefit-D(".5"))/(cost+D(".5")),(benefit+D(".5"))/(cost-D(".5"))
    assert (low<D("1.49")<high) == (benefit==613)
assert D(342)*70000==23940000
print("342 QALYs valued at GBP 70,000 = GBP 23.94m")
