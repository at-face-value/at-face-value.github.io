delta_c = 460673-308598
delta_q = 7.52-5.64
lo,hi = delta_c/(delta_q+.01),delta_c/(delta_q-.01)
assert lo < 80700 < hi
print(f"Displayed base ICER {delta_c/delta_q:.2f}; QALY-rounding interval {lo:.2f} to {hi:.2f}")
print(f"Higher housing-cost ICER exceeds USD 100,000 by USD {120826-100000:,}")
print(f"Cost interval endpoint difference USD {485000-483251:,}; text rounded to thousands USD {round(483251,-3):,}")
