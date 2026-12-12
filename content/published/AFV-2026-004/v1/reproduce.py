"""Reconstruct Engel et al. Table 3 and the Appendix 5/7 VICT cost envelope."""
from decimal import Decimal as D

home, total = 1445, 4791
savings = D(4747013)
base = sum(map(D, ("812882.48", "134030.96", "1275016.40")))
established = sum(map(D, ("812882.48", "134030.96", "1842988.10")))
annual = home * D("393.06")
inferred = savings + D(5335374)
five_fees = established + 5 * annual
discounted = established + sum(annual / D("1.03")**t for t in range(5))
six_fees = five_fees + annual
print(f"Base establishment={base:,.2f}, combined SA1 establishment={established:,.2f}")
print(f"SA1 establishment per participant={established/total:.6f}; per home={D('1842988.10')/home:.6f}")
print(f"Base BCR={savings/base:.8f}; inferred SA1 cost={inferred:,.2f}; reported BCR={savings/inferred:.8f}")
print(f"Annual home broadband={annual:,.2f}; 5-fee ceiling={five_fees:,.2f}; excess={inferred-five_fees:,.2f}")
print(f"Conditional lower BCR={savings/five_fees:.8f}; zero-death discounted t=0..4 cost={discounted:,.2f}")
print(f"One-fee scenario BCR={savings/(established+annual):.8f}; six-fee stress BCR={savings/six_fees:.8f}")
print(f"Undiscounted implied home fee-years per person={(inferred-established)/annual:.6f}")
print(f"Undiscounted break-even home fee-years per person={(savings-established)/annual:.6f}")
print(f"Literal VICT depression-probability product={D('.217')*D('5.5')}")
assert savings < five_fees < inferred
