from decimal import Decimal as D

# Ibbetson et al., Table 4 displayed inputs. The zero row is a common baseline.
displayed = {
    "CS1": [("B1D3+",2621,"1.470"),("A1",5646,".907"),("A1D1",5646,"1.157"),
            ("B2D3+",7257,"1.497"),("C1a",8703,"1.223"),("A2",13958,"1.059"),
            ("A2D1",13958,"1.243"),("A1A2D1",19184,"1.358"),("C1b",22160,"1.223"),
            ("C2a",23347,"1.475"),("C2b",40438,"1.475")],
    "CS2": [("C1a",295,".031"),("C1b",753,".031"),("A1",788,".030"),
            ("A1D1",788,".046"),("B1D3+",943,".060"),("B2D3+",1380,".096"),
            ("A2",1728,".023"),("A2D1",1728,".055"),("C2a",1980,".035"),
            ("A1A2D1",2506,".062"),("C2b",4129,".035")],
    "CS3": [("A1",1281,".095"),("A1D1",1281,".202"),("B1D3+",1785,".249"),
            ("C1a",1981,".153"),("B2D3+",2466,".311"),("A2",4012,".132"),
            ("A2D1",4012,".212"),("C1b",5067,".153"),("A1A2D1",5481,".261"),
            ("C2a",6968,".230"),("C2b",14565,".230")],
}
threshold = D(20000)

def slope(left, right):
    return (right[1]-left[1])/(right[2]-left[2])

for home, rows in displayed.items():
    options = [("Baseline", 0, D(0))] + [
        (label, cost, D(effect)) for label, cost, effect in rows
    ]
    frontier = []
    for point in sorted(options, key=lambda item: (item[1], -item[2])):
        if frontier and point[2] <= frontier[-1][2]:
            continue
        while len(frontier) > 1 and slope(frontier[-2], frontier[-1]) >= slope(frontier[-1], point):
            frontier.pop()
        frontier.append(point)
    print(f"{home} frontier using the displayed rounded means")
    for left, right in zip(frontier, frontier[1:]):
        print(f"  {left[0]} -> {right[0]}: GBP {slope(left,right):,.2f}/QALY")
    scored = {label: threshold*effect-cost for label, cost, effect in options}
    winner = max(scored, key=scored.get)
    published = {"CS1":"B1D3+","CS2":"C1a","CS3":"A1D1"}[home]
    print(f"  Highest Table 4 mean NMB: {winner}, GBP {scored[winner]:,.0f}; "
          f"difference vs text selection GBP {scored[winner]-scored[published]:,.0f}")

# Independently printed Table A1 amounts from unrounded estimands.
for home, d3, high_cost_best, comparison in (
    ("CS1", 29411, 26771, None),
    ("CS2", 1122, 542, 324),
    ("CS3", 5225, 3761, 2763),
):
    print(f"{home} Table A1: D3+ GBP {d3:,}; top Table 4 option GBP {high_cost_best:,}")
    if comparison is not None:
        print(f"  Published NMB difference between top Table 4 and text option: "
              f"GBP {high_cost_best-comparison:,}")
