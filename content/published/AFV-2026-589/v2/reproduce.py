from decimal import Decimal as D
before = list(map(D, ["8.70","31.44","28.53","18.07","13.26"]))
after = list(map(D, ["7.82","30.10","26.37","19.99","15.72"]))
assert sum(before) == sum(after) == 100
print(f"Medium share {before[2]}% to {after[2]}%; change {after[2]-before[2]} percentage points")
print(f"High and very high combined {sum(before[-2:])}% to {sum(after[-2:])}%")
