"""ESOGIP Annex 4 Tables 4.1, 4.2, 4.7 and paragraph 13."""
tons_per_year, years, price = 31_741, 16, 50
base_npv, enhanced_npv = 73_000_000, 110_000_000
discount, origin, first_year = .07, 2016, 2020
quantity = tons_per_year * years
undiscounted = quantity * price
reported_increment = enhanced_npv - base_npv
print(f"Lifetime tons: {quantity:,}; fixed-price gross benefit: USD {undiscounted:,.0f}")
print(f"Reported NPV increment: USD {reported_increment:,}; excess over gross value: USD {reported_increment-undiscounted:,}")
print(f"Minimum increment under whole-million rounding: USD {reported_increment-1_000_000:,}")
print(f"Illustrative undiscounted break-even accounting price: USD {reported_increment/quantity:.2f}/t")
for first_payment_offset in (0, 1, first_year - origin, first_year - origin + 1):
    pv = sum(tons_per_year * price / (1 + discount) ** (first_payment_offset + year)
             for year in range(years))
    print(f"First payment t={first_payment_offset}: carbon PV USD {pv:,.2f}; implied price USD {price*reported_increment/pv:.2f}/t")
