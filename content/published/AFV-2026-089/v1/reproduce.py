"""Compare GDP percentages in Carvalho et al. Table 5 against stated GDP inputs."""
from decimal import Decimal as D

countries = ("Samoa", "Tonga", "Tuvalu", "Vanuatu")
gdp = (4030, 3749, 3084, 2861)
pct_pp = (42, 58, 73, 60)
joint = (1809, 2531, 2972, 1836)
societal = (1779, 2500, 2950, 1801)
pct_soc = (41, 57, 73, 59)
costs_only = (403, 605, 734, 416)
pct_costs = (9, 14, 18, 14)
world_bank_snapshot = ("4351.942349", "4788.833505", "5058.852666", "3635.623449")
for country, nominal, i, p, social, p_social, cost, p_cost, current in zip(
        countries, gdp, joint, pct_pp, societal, pct_soc, costs_only, pct_costs,
        world_bank_snapshot, strict=True):
    # Interval that can reproduce the printed whole-dollar ICER and
    # whole-percentage ratio under rounding to nearest.
    reported_pairs = ((i, p), (social, p_social), (cost, p_cost))
    low = max(100*(D(n)-D(".5"))/(D(m)+D(".5")) for n,m in reported_pairs)
    high = min(100*(D(n)+D(".5"))/(D(m)-D(".5")) for n,m in reported_pairs)
    pct = 100*D(i)/nominal
    print(f"{country}: bundle {pct:.3f}% vs printed {p}%; "
          f"societal {100*D(social)/nominal:.3f}%; costs-only {100*D(cost)/nominal:.3f}%; "
          f"common implied GDP range USD [{low:,.2f}, {high:,.2f}]; "
          f"bundle using December 2026 WDI snapshot {100*D(i)/D(current):.3f}%")
    assert low > nominal
samoa = D(2542) / gdp[0]
lower_dollars = D(".61") * gdp[0]
print(f"Samoa rotavirus: {samoa:.6f}x GDP vs. printed 0.59x; "
      f"USD {D(2542)-lower_dollars:.2f} above the stated lower threshold USD {lower_dollars:.2f}")
assert samoa > D(".61")
assert all(i < n for i,n in zip(joint,gdp,strict=True))
