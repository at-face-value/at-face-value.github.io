from decimal import Decimal as D
arm_rows = (
    ("Current standard", "136.58", ("0","27.01","109.13","3.29",".16")),
    ("Current imaging", "13.20", ("1.78","2.04","8.26",".25",".01")),
    ("Expanded standard", "78.93", ("0","15.55","62.83","2.19",".08")),
    ("Expanded imaging", "51.81", ("7.63","8.76","35.44",".90",".05")),
)
totals = []
for name, shown, values in arm_rows:
    total = sum(map(D, values))
    totals.append(total)
    print(f"{name}: subtotal CADm {total}; reported {shown}; difference {total-D(shown):+}")
    assert abs(total-D(shown)) > D(".03")
current, expanded = sum(totals[:2]), sum(totals[2:])
print(f"Component-based scenario totals CADm {current} and {expanded}; savings {current-expanded}")
print(f"Published scenario savings CADm {D('149.77')-D('130.74')}")
print(f"Year one current standard component sum CADm {sum(map(D,('5.40','21.83','.34','.03')))}")
