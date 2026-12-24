wages,spend,headline = 224,280,305
print(f"Reported ratio from totals {headline/spend:.6f}")
for other in (headline-wages,3+7+40+30):
    print(f"EUR {other}m other: wage share required {(spend-other)/wages:.6%}; no wages {other/spend:.6f}; half {(other+.5*wages)/spend:.6f}")
