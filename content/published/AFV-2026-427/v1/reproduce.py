from decimal import Decimal as D

endpoint = (D(".08"), D(".10"))
change = (D(".085"), D(".095"))
lower, upper = endpoint[0]-change[1]/2, endpoint[1]-change[0]/2
assert (lower, upper) == (D(".0325"), D(".0575"))
cost, threshold = D("714"), D("50000")
assert lower*threshold-cost > 0
cross_sectional = ((endpoint[0]-D(".01"))/2, (endpoint[1]+D(".01"))/2)
print(f"Paired linear-area bounds: {lower} to {upper}")
print(f"Cross-sectional bounds: {cross_sectional[0]} to {cross_sectional[1]}")
print(f"Rounded-input published ICER: {cost/D('.09'):.4f}; QALYs implied by reported ICER: {cost/D('7993'):.6f}")
print(f"Conditional ICER: {cost/upper:.2f} to {cost/lower:.2f}; NMB {lower*threshold-cost:.2f} to {upper*threshold-cost:.2f}")
