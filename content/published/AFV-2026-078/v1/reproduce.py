"""Check ADB Sikkim project 57230-001, Economic Analysis, Annex 3(i), Tables 2 and 4."""
from decimal import Decimal as D

# Table 2, INR million in 2024 prices: water projects in printed order.
water_capital = tuple(map(D, ("834.32", "430.35", "559.58", "794.47")))
water_financial = tuple(map(D, ("1201.05", "619.51", "805.55", "1143.68")))
sanitation_capital = tuple(map(D, ("545.81", "262.82", "282.97", "477.49")))
transport_capital = tuple(map(D, ("1838.36", "1322.77", "1406.26", "1124.90",
                                  "950.91", "949.01", "967.97")))


def vector(*cells):
    return tuple(map(D, cells))


# Table 4 order: base, construction +10%, O&M +10%, benefits -10%, one-year delay.
project = vector("3655.1", "2781.5", "3549.3", "2310.1", "3021.1")
towns = [
    vector("831.7", "646.4", "807.0", "538.6", "690.2"),
    vector("459.0", "315.1", "439.6", "249.8", "369.3"),
    vector("980.6", "845.8", "963.0", "730.1", "842.9"),
    vector("765.5", "585.0", "746.1", "489.1", "635.7"),
    vector("218.8", "120.9", "208.2", "88.4", "167.0"),
    vector("255.3", "190.3", "248.3", "157.7", "208.0"),
    vector("144.2", "77.9", "137.1", "56.3", "108.0"),
]
water = vector("1903.9", "1317.2", "1840.5", "1063.4", "1518.0")
sanitation = vector("241.4", "133.8", "223.0", "91.3", "191.4")
transport = vector("1903.9", "1317.2", "1840.5", "1063.4", "1518.0")


def main():
    observed = water[0] - water[1]
    observed_lower = observed - D(".10")  # Two cells displayed to nearest 0.1.
    # Allow each tabulated water project cost to be at its upper rounding endpoint.
    total_capital_upper = sum(water_capital) + len(water_capital) * D(".005")
    # Nonnegative expenditures after the reference date cannot have a larger PV
    # than their undiscounted sum.
    upper_loss = D(".10") * total_capital_upper
    print(f"Water capital {sum(water_capital):,.2f}; observed loss {observed:,.1f}")
    print(f"Rounding-aware minimum observed loss {observed_lower:,.3f}")
    print(f"Rounding-aware maximum isolated 10% water capital loss {upper_loss:,.3f}")
    print(f"Minimum excess beyond upper bound {observed_lower-upper_loss:,.3f}")
    print(f"Minimum implied capital PV {10*observed_lower:,.2f}; "
          f"minimum unlisted capital PV {10*observed_lower-total_capital_upper:,.2f}")
    print(f"10% of water financial capital {D('.10')*sum(water_financial):,.3f}; "
          f"10% of combined water and sanitation economic capital "
          f"{D('.10')*(sum(water_capital)+sum(sanitation_capital)):,.3f}")
    print(f"Maximum water PV hit if all capital in 2025, assuming 2024 discount origin "
          f"{upper_loss / D('1.09'):,.3f}")
    print(f"Transport-only undiscounted 10% capital upper bound "
          f"{D('.10')*sum(transport_capital):,.3f}")
    assert observed_lower > upper_loss
    assert water == transport

    labels = ["Base", "Construction", "O&M", "Benefit", "Delay"]
    for label, total, town_cells, w, sanit, t in zip(
            labels, project, zip(*towns, strict=True), water, sanitation, transport, strict=True):
        town_difference = sum(town_cells) - total
        sector_difference = w + sanit + t - total
        residual_water = total - sanit - t
        print(f"{label}: town sum-minus-total {town_difference:+.1f}; "
              f"sector sum-minus-total {sector_difference:+.1f}; "
              f"water residual if other sectors are preserved {residual_water:.1f}")
        assert abs(town_difference) <= D(".4")  # Seven towns plus displayed project total.
        assert abs(sector_difference) > D(".2")  # Three sectors plus displayed total.
    print(f"Water loss from residual only, assuming both other sector rows are right: "
          f"{(project[0]-sanitation[0]-transport[0])-(project[1]-sanitation[1]-transport[1]):,.1f}")


if __name__ == "__main__":
    main()
