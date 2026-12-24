from decimal import Decimal as D, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_HALF_DOWN

for stressed in ("36.5","35.6"):
    rise = D(stressed) - D("35.2")
    print(f"Reported increase {rise:.1f} pp; lower rounding bound {rise-D('.10'):.2f} pp")
    assert rise - D(".10") > 0
expected = 2*233-255
print(f"Proportional +20% capital ENPV: {expected} vs 221; gap {221-expected}; rounding allowance 2 UA million")
test = 5*230-3*215-2*255
boundary = (D("254.5"), D("230.5"), D("214.5"))
assert 5*boundary[1]-3*boundary[2]-2*boundary[0] == 0
for method in (ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_HALF_DOWN):
    values = tuple(int(x.quantize(D("1"), rounding=method)) for x in boundary)
    assert values != (255, 230, 215)
    print(f"Maintenance identity residual {test}; boundary rounding under {method}: {values}")
