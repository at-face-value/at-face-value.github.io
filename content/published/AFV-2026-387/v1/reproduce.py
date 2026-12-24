from decimal import Decimal as D
pairs = (
    ("Full cost base EIRR", "16.2","16.5"),
    ("Full cost base PV USDm", "19.7","20.2"),
    ("Direct cost base EIRR", "23.2","23.5"),
    ("Direct cost base PV USDm", "25.4","25.6"),
    ("Low carbon EIRR", "15.3","14.2"),
    ("High carbon EIRR", "14.5","11.8"),
)
for label,prose,table in pairs:
    gap=D(table)-D(prose)
    assert abs(gap)>D(".1")
    print(f"{label}: prose {prose}, table {table}, table minus prose {gap:+}")
