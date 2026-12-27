base, shock, elasticity = 3164281,.10,-1.36
change = base*shock*elasticity
print(f"Technology sensitivity implied change PHP {change:,.2f}; effective year-zero base PHP {-change/shock:,.2f}")
print(f"If the full machinery subtotal is affected at year zero, NPV PHP {base-35550000*shock:,.2f}")
capital, annual_net = 48140000,11986000-3700000
annuity = sum(annual_net/1.10**t for t in range(1,11))
print(f"Rounded level-flow illustration NPV PHP {annuity-capital:,.2f}")
