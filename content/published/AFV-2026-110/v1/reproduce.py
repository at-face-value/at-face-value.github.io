"""Rebuild five-year arm totals from rounded first-year costs in Table 3."""
training = (9341, 0, 9324, 0)
year_one = (74820, 79206, 121918, 117422)
published = (360469, 424738, 613102, 629672)

def five_year_cost(first, setup, multiplier):
    return setup + (first - setup) * sum(multiplier ** year for year in range(5))

up = [five_year_cost(first, setup, 1.035) for first, setup in zip(year_one, training)]
discounted = [five_year_cost(first, setup, 1 / 1.035) for first, setup in zip(year_one, training)]
level = [five_year_cost(first, setup, 1) for first, setup in zip(year_one, training)]
for index, arm in enumerate(("D-SP", "D-NP", "TR-IP", "TR-NP")):
    print(f"{arm}: printed {published[index]}, compounded {up[index]:.2f}, residual {up[index]-published[index]:+.2f}, discounted {discounted[index]:.2f}, level {level[index]:.2f}")
for name, values in (("printed", published), ("compounded", up), ("discounted", discounted), ("level", level)):
    print(f"{name}: D savings {values[1]-values[0]:.2f}, TR savings {values[3]-values[2]:.2f}")
