combined, water, sanitation = 37.3, 36.5, .6
residual = combined - water - sanitation
print(f"Table 4 combined ENPV residual USD {residual:.2f}m; rounding interval {residual-.15:.2f} to {residual+.15:.2f}m.")
print(f"Combined benefits less subprojects: {78.5-70.7-7.8:.2f}m. Combined costs less projects: {41.2-34.2-7.2:.2f}m.")
print(f"Sanitation benefits -10% via rounded Table 4 streams: 0.9×7.8−7.2 = {0.9*7.8-7.2:.2f}m; Table 5 −0.1m and EIRR 5.8% vs 6% hurdle. Combined 10.8% and 29.5m.")
assert residual > .15 and 5.8 < 6 < 10.8
