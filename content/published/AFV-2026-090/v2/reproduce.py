from math import fsum, log

# EPA March 2024 RIA, Tables 1-1, 3-6 to 3-8, 6-1, millions of 2021 US dollars.
rows = (
    ("Option 1", 543, 37, 446, 51),
    ("Option 2 (final)", 932, 63, 773, 88),
    ("Option 3", 1025, 69, 861, 97),
)
discounted = (
    ((194,24,23,22,22,21,20,20,19,19,18,18,17,17,16,16,15,15,14,14),
     (194,23,21,20,19,17,16,15,14,13,12,12,11,10,9,9,8,8,7,7)),
    ((360,39,38,37,35,34,33,32,32,31,30,29,28,27,26,26,25,24,23,23),
     (360,37,35,33,30,28,27,25,23,22,20,19,18,17,15,14,14,13,12,11)),
    ((435,40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,26,25,24,23),
     (435,39,36,34,31,29,27,26,24,22,21,20,18,17,16,15,14,13,12,11)),
)

def factor(rate, first, count=20):
    return fsum((1+rate)**(-year) for year in range(first,first+count))

for (name,p3,a3,p7,a7),series in zip(rows,discounted):
    print(name)
    for rate,pv,eav,annual_rows in zip((.03,.07),(p3,p7),(a3,a7),series):
        ordinary = factor(rate,1)
        first_now = factor(rate,0)
        lo,hi = (pv-.5)/ordinary,(pv+.5)/ordinary
        matches = hi >= eav-.5 and lo <= eav+.5
        print(f"  {rate:.0%}: published PV {pv}, EAV {eav}; displayed discounted rows sum to {sum(annual_rows)}")
        print(f"  Factors ordinary {ordinary:.8f}, first payment now {first_now:.8f}")
        print(f"  Recalculated EAV ordinary {pv/ordinary:.5f}, first payment now {pv/first_now:.5f}")
        print(f"  Ordinary EAV rounding interval: [{lo:.4f}, {hi:.4f}]; matches reported EAV rounding: {matches}")
        years = -log(1-rate*pv/eav)/log(1+rate)
        print(f"  Implied horizon at stated rate if printed values are exact: {years:.4f} years")
        assert matches == (rate == .03)

# Separate 2026 proposal (91 FR 12700, V.D), savings in 2024 dollars over 2026–2045.
for rate, pv, eav in ((.03,630,43),(.07,510,48)):
    equivalent=pv/factor(rate,1)
    print(f"2026 proposal {rate:.0%} annualized saving: {equivalent:.4f}; published {eav}")

# Filed workbook, 2021 million USD. Costs!V124/W124, N124/O124, F124/G124.
annuity = (1 - 1.07**-20) / 0.07
for pv3, pv7 in ((543.230526, 446.045126), (931.883697, 772.576481), (1025.018509, 860.695169)):
    print(f'7% PMT on 3% and 7% PV: {pv3 / annuity:.6f}, {pv7 / annuity:.6f}; first payment now {pv7 / (annuity * 1.07):.6f}')
print(f'Final option engineering: {33.550974 + 39.944602 + 6.851197:.6f}')
