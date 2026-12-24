rows = (
    ("Total public sector", -146, -33, 342),
    ("Community", -82, 32, 132),
    ("Wider community", -98, 47, 148),
)
assert 22-120 == -98
for name, point, lower, upper in rows:
    new_lower,new_upper = -upper,-lower
    print(f"{name} GBP: point {point:+}, reported [{lower:+}, {upper:+}], "
          f"opposite contrast [{new_lower:+}, {new_upper:+}]")
    assert new_lower <= point <= new_upper
