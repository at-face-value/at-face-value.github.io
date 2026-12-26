print(29157184*.21/1000,29157184*.21/100,78585183.29*.231,78585183.29*.236)

# Rodrigues Table 1, spina bifida, ages 11–20 through >81.
ages_11_plus = sum((9879808.22, 2891840.02, 1449892.81, 980280.20, 924586.36, 712451.08, 225509.77, 89098.39))
base, decline = 78585183.29, .231
print(f"All-age base: BRL {base:,.2f}; age 11+: BRL {ages_11_plus:,.2f}")
print(f"Literal aggregate: BRL {base*decline:,.2f}; proportional matched-cost illustration: BRL {base*decline/(1-decline):,.2f}")
print(f"On the remaining age base alone: BRL {(base-ages_11_plus)*decline:,.2f} literal and BRL {(base-ages_11_plus)*decline/(1-decline):,.2f} proportional")
