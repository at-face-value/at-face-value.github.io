from itertools import product
cost, icer, wtp, nmb = 3280, 3094, 38346, 37475
bounds = [c*(w/i-1) for c,i,w in product(*[(x-.5,x+.5) for x in (cost,icer,wtp)])]
assert max(bounds) < nmb-.5
print(f"Observed control mean above interval endpoint by EUR {13973-11851:,}")
print(f"Incremental life-years inferred from ICER {cost/icer:.6f}; inferred from NMB {(cost+nmb)/wtp:.6f}")
print(f"Compatible NMB from common estimates EUR {min(bounds):,.2f} to {max(bounds):,.2f}")
