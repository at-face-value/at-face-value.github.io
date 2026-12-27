from decimal import Decimal as D
rows = [("Seed and recruit","92.6","525.4","620.5"),("One-off","238.5","766.9","1001.7")]
for label,mortality,disability,printed in rows:
    computed=D(mortality)+D(disability)
    print(f"{label}: displayed components total {computed}; difference from listed DALY {computed-D(printed):+.1f}")
