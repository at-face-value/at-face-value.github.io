from decimal import Decimal as D
base, stress, other = map(D, ("268.350","289.114","262.348"))
gap=stress-base
print(f"Published adverse scenario difference USDm {gap:+}; EIRR difference {D('16.4')-D('15.8'):+} pp")
print(f"Gross affected PV required to generate the increase USDm {gap/D('.1')}")
print(f"PV effect of reported broad non-incremental benefit shock USDm {base-other}")
print(f"First displayed cost alone reduces NPV by at least USDm {0.1*2.660/(1.09**3):.6f} with 2023 at time zero")
assert gap>0
