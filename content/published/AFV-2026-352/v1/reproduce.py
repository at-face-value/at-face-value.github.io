from decimal import Decimal as D
population = D("24791667")
entries = population * D(".02")
average = (D("24.85")*40*52 + D("415.17")*52)/2
earnings = entries * average * 10 / D("1000000000")
share = D(".145")
printed_base = D("131.7")
print(f"Entrants {entries:,.2f}; equal-weight annual earnings USD {average:,.2f}")
print(f"Printed base surplus USD bn {printed_base*share:.6f}")
print(f"Rebuilt earnings USD bn {earnings:.6f}; surplus {earnings*share:.6f}")
print(f"Share needed with printed earnings: {D('26.3')/printed_base:.4%}")
print(f"Level tax total USD bn: {D('2.19')*10}; 17% of printed earnings: {printed_base*D('.17')}")
assert (earnings*share).quantize(D(".1")) == D("26.3")
