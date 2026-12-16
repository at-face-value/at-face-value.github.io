"""Check 30-year maintenance discount timing in Zhou et al., Table 1 and Eq. 2."""
from decimal import Decimal as D

rates = tuple(map(D, ("-.02", ".045", ".08")))
rows = (
    ("Salt marshes", D("95.4"), ("97.4", "40.6", "29.0")),
    ("Mangroves", D("96.4"), ("98.4", "41.0", "29.3")),
    ("Seagrass beds", D("45.7"), ("46.6", "19.4", "13.9")),
)
half = D(".05")
for index, rate in enumerate(rates):
    end = D(".025") * sum((1+rate)**-year for year in range(1,31))
    start = end*(1+rate)
    for label, capital, printed_strings in rows:
        printed = D(printed_strings[index])
        print(f"{label}, {rate:+.2%}: published {printed:.1f}, start-paid "
              f"{capital*start:.3f}, end-paid {capital*end:.3f} thousand USD/ha")
        assert (capital-half)*start <= printed+half and (capital+half)*start >= printed-half
        assert (capital-half)*end > printed+half or (capital+half)*end < printed-half
    print(f"Relative total restoration cost change when moving to end-year: "
          f"{(1+end)/(1+start)-1:+.3%}")
