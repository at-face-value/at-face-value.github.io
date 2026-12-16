"""Replay the report's annual population EVPI with both rate denominators."""

from decimal import Decimal


round_population = Decimal("67000000")
ons_population = Decimal("67026292")
proxy_share = Decimal("0.02")
source_numerator = Decimal("1142.5")
reported_population = Decimal("153095")
per_person = (Decimal("2374"), Decimal("4047"))

assert round_population * proxy_share * source_numerator / 10_000 == reported_population

for label, population in (("Rounded UK population", round_population),
                          ("Exact ONS population", ons_population)):
    print(label)
    for denominator in (10_000, 100_000):
        cohort = population * proxy_share * source_numerator / denominator
        values = tuple(cohort * value / 1_000_000 for value in per_person)
        print(f"  Per {denominator:,}: {cohort:,.3f} proxy entrants; "
              f"GBP {values[0]:,.5f}m and {values[1]:,.5f}m annual EVPI")

# Linear rescaling of authors' reported rounded two-year amounts. This does
# not reconstruct or change their inter-year discount or decision horizon.
print("Proportional two-year report amounts: GBP 72.0m and 122.8m")
