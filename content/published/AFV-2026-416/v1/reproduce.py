baseline=(40,535,555,565)
revision=(215,0,-10,-15)
reported=(225,535,540,550)
for year,(base,change,total) in enumerate(zip(baseline,revision,reported),2028):
    print(year,base+change,total,total-base-change)
assert reported[0]-baseline[0]-revision[0] == -30
print("Maximum display-rounding gap:",3*2.5)
