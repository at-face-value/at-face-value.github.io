from decimal import Decimal as D

# CDA-AMC PC0394, Table 3 and overall results, and Appendix 4.
dc = D(285413)-D(89556)
ratio_lo, ratio_hi = (dc-1)/D(".32"), (dc+1)/D(".30")
print(f"Incremental cost CAD {dc:,}; conservative ICER range [{ratio_lo:,.2f}, {ratio_hi:,.2f}].")
assert D(481709) < ratio_lo < D(642249) < ratio_hi
for ratio in (481709, 642249):
    print(f"CAD {ratio:,}/QALY implies {dc/ratio:.9f} QALYs at displayed incremental cost.")
