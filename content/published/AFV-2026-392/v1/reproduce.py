from statistics import mean
cost, revenue, rent = 36.5,55.7,14
profit=revenue-cost
print(f"Explicit reported profit VNDm {profit:.1f}; removing stated rent {profit+rent:.1f}; adding rent again {profit-rent:.1f}")
profits=(10.1,13.1,6.5)
areas=(.4,.6,.3)
print(f"Pooled VNDm per hectare {sum(profits)/sum(areas):.6f}; mean normalized {mean(p/a for p,a in zip(profits,areas)):.6f}")
print(f"Second division of displayed per-hectare amount gives {22.9/3:.6f}")
