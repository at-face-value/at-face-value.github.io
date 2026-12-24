n = 1000
lo, hi = 48_754, 111_000
points = [(45_000, 0.15), (120_000, 0.85)]
assert points[0][0] < lo < hi < points[1][0]
for (threshold, plotted), bound in zip(points, (0.025, 0.975)):
    print(f"TRY {threshold:,}: plot about {plotted:.0%}; common-draw bound {bound:.1%}; "
          f"gap about {abs(plotted - bound)*n:.0f} draws")
cost = 62_721.22 - 39_752.24
effect = (21-8)/45
print(f"Crude cost per injury averted: TRY {cost/effect:,.2f}")
print(f"Crude net benefit at plotted reference: TRY {74_496*effect-cost:,.2f}")
