threshold = 9.0
test = 8.7
print(f"Combined worst case: EIRR {test:.1f}%, hurdle {threshold:.1f}%, shortfall {threshold-test:.1f} pp, ENPV JPY -1,439.4m.")
print(f"Three additive adverse shocks at 9% before delay using Table 3 deltas: JPY {11278.6+18589.0+7019.5-2*19040.1:,.1f}m.")
print(f"Independent three-shock check using Table 5 base cost and benefit PVs: JPY {60103*.80-38807*1.20-2255*1.20:,.1f}m, before same-scenario delay.")
assert test+.05 < threshold and -1439.4 < 0
