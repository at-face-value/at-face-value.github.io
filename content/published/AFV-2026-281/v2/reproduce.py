eligible = 276516000*.2*.27
print(eligible,eligible*.67,eligible*23/34,21.51*eligible*(23/34-.67))

# Publisher Figures 1–2 and Tables 3–5.
eligible = 276516000 * .20 * .27
avoided = eligible * .67
print(f"England modelled starting consultations {eligible:.2f}; projected substitutions {avoided:.2f}")
for label, encounters, swabs in (
    ("One-for-one replacement", avoided, avoided),
    ("Starting cohort consulted and swabbed", eligible, eligible),
    ("Starting cohort consulted with pilot swab share", eligible, eligible*36/59),
):
    net = 31*avoided - 7.30*encounters - 2.16*swabs
    print(f"{label}: 2018/19 pounds {net:,.2f}")
print(f"Directly prorating the £44 hourly wage leaves £{31-44/6-2.16:.6f} per replacement")
