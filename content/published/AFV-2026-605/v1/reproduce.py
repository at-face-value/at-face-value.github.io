from decimal import Decimal as D
count, level=5,D(".10")
print(f"Per-test level {level/count}")
for p in map(D,[".032",".044"]):
    print(f"Partial wealth comparison: raw {p}; familywise adjusted {min(1,count*p)}")
