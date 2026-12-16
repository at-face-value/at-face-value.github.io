"""Audit aggregate scenarios from SOR/2025-279 Table 9 and adjacent prose."""
from decimal import Decimal as D

benefits, costs = D(6091), D(618)
for shock in (D(".25"), D(".50")):
    b, c = benefits*(1-shock), costs*(1+shock)
    print(f"At 7% with {shock:.0%} opposite shocks: benefits CAD {b:,.2f}m, "
          f"costs CAD {c:,.2f}m, net CAD {b-c:,.2f}m")
print(f"50% uplift of all CAD808m: CAD {D(808)*D('1.5'):,.2f}m")
print(f"50% uplift of CAD794m private only, CAD14m govt fixed: CAD {D(794)*D('1.5')+14:,.2f}m")
print(f"Minimum rounding gap versus CAD1,217m: CAD {D('1216.5')-D('808.5')*D('1.5'):,.2f}m")
print(f"Hypothetical fixed cost needed for CAD1,217m with unchanged total baseline: "
      f"CAD {D(808)-(D(1217)-808)/D('.5'):+,.2f}m")
assert D("808.5") * D("1.5") < D("1216.5")
