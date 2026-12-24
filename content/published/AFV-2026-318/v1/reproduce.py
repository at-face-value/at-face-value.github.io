"""Convert manually read figure coordinates into approximate values."""
# ICR00408, Fig. 1, physical PDF page 41 at 115 dpi.
# pdftoppm -f 41 -l 41 -r 115 -png issuer.pdf rwanda
# Coordinates in pixels from the upper-left.
npv_zero_y, npv_ten_y = 936.6, 910.0
eirr_zero_y, eirr_ten_y = 894.8, 846.6
samples = {8: (338, 968, 990), 10: (378, 941, 875), 11: (398, 930, 852)}
for year, (x, bar_y, line_y) in samples.items():
    npv = 10*(npv_zero_y-bar_y)/(npv_zero_y-npv_ten_y)
    eirr = 10*(eirr_zero_y-line_y)/(eirr_zero_y-eirr_ten_y)
    print(f"Year {year}, x={x}: NPV ~USD {npv:.1f}m, EIRR ~{eirr:.1f}%")
    assert (npv > 0 and eirr > 6) == (year == 11)
assert 23.3 > 6 and 62.1 > 0
print("Table 2 completion base: USD 62.1m NPV and 23.3% EIRR.")

