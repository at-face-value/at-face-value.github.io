from decimal import Decimal as D

# RR1036 Tables 4.6 to 4.8.
rows = [
    ("SCR in-work", [("2.30","2.34","12.98"),("4.14","4.22","5.43"),("1.26","1.28","32.60")]),
    ("Pooled out-of-work", [("1.21","1.22","30.44"),("2.31","2.34","5.51"),(".63",".64","97.05")]),
    ("SCR out-of-work", [("2.00","2.03","10.09"),("3.75","3.80","3.57"),("1.02","1.04","47.02")]),
]
incompatible = 0
for group, inputs in rows:
    for scenario, values in zip(("Reference","Optimistic","Pessimistic"), inputs):
        lo, hi, below = map(D, values)
        if lo > 1:
            max_coverage = 100-below
            where = "above"
            incompatible += max_coverage < 95
        else:
            assert hi < 1
            max_coverage = below
            where = "below"
        print(f"{group} {scenario}: {lo:.2f}-{hi:.2f} wholly {where} 1; "
              f"maximum mass {max_coverage:.2f}%")
print(f"Cases incompatible with a 95% same-draw interval: {incompatible}")
print("The other above-break-even row has 3.57% below 1, exceeding a 2.5% lower tail.")
print("Illustration only: with 10,000 draws and SD 0.51, a mean-based 95% half-width is "
      f"{D('1.96')*D('.51')/100:.4f}.")
