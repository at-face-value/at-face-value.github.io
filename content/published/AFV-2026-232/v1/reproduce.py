peso_b, peso_c = 832800395456.89, 54158800000.00
usd_b, usd_c = 14325407674.45, 931612056.61
for label, b, c in (("PHP", peso_b, peso_c), ("USD", usd_b, usd_c)):
    print(f"{label}: BCR {b/c:.9f}; NPV {b-c:,.2f}")
fx = peso_b/usd_b
print(f"Table 9 implied exchange rate PHP {fx:.6f} per USD; numerically converting the dimensionless BCR gives {peso_b/peso_c/fx:.6f}.")
print(f"Table 4 printed USD million benefit 14.33 implies BCR {14.33e6/931632698.40:.6f} if used literally.")
assert round(peso_b/peso_c, 2) == round(usd_b/usd_c, 2) == 15.38
