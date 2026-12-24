"""Reproduce the ADB Kiribati completion report and test cohort benefit timing.
Run with Python 3.10+ from any working directory. Requires only the standard library.
"""
import csv
import json
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 45
D = Decimal
ROOT = Path(__file__).resolve().parent
HURDLE = D("0.12")
LIFE = 18
WINDOW = 30
YEARS = range(1, WINDOW + LIFE + 1)
ANNUAL = (D(12400) - D(4000)) * D("0.66") * D("1.05")
LIFETIME = LIFE * ANNUAL

with (ROOT / "table_a8_3.csv").open(encoding="utf-8", newline="") as source:
    rows = list(csv.DictReader(source))
assert [int(row["year"]) for row in rows] == list(range(1, WINDOW + 1))
costs = {int(row["year"]): D(row["printed_total_costs"]) for row in rows}
gross = {int(row["year"]): D(row["printed_total_benefits"]) for row in rows}
net = {int(row["year"]): D(row["printed_net_benefits"]) for row in rows}
implied = {year: costs[year] + net[year] for year in costs}


def pv(flows, rate=HURDLE):
    return sum(value / (1 + rate) ** year for year, value in flows.items())


def scale(flows, multiplier):
    return {year: amount * multiplier for year, amount in flows.items()}


def net_flows(benefits, scenario_costs):
    return {
        year: benefits.get(year, D(0)) - scenario_costs.get(year, D(0))
        for year in YEARS
    }


def bisect(function, low, high):
    assert function(low) * function(high) <= 0
    for _ in range(115):
        midpoint = (low + high) / 2
        if function(low) * function(midpoint) <= 0:
            high = midpoint
        else:
            low = midpoint
    return (low + high) / 2


def report(benefits, scenario_costs):
    flows = net_flows(benefits, scenario_costs)
    signs = [value > 0 for value in flows.values() if value]
    sign_changes = sum(first != second for first, second in zip(signs, signs[1:]))
    eirr = None
    if sign_changes == 1 and pv(flows, D("-0.8")) * pv(flows, D(2)) < 0:
        eirr = bisect(lambda rate: pv(flows, rate), D("-0.8"), D(2))
    npv = pv(flows)
    return {
        "pv_costs": pv(scenario_costs),
        "pv_benefits": pv(benefits),
        "npv": npv,
        "eirr": eirr,
        "cash_flow_sign_changes": sign_changes,
        "clears_12_percent": npv >= 0,
    }


def fitted_cohorts(base):
    cohorts = {4: D(107), 5: D(113)}
    for year in range(6, WINDOW + 1):
        cohorts[year] = base * D("0.13") * D("1.05") ** min(year - 5, 11)
    return cohorts


def annualize(lump_flows, lag, growth=D(0), last_year=max(YEARS)):
    benefits = dict.fromkeys(YEARS, D(0))
    for cohort_year, lump in lump_flows.items():
        for offset in range(LIFE):
            year = cohort_year + lag + offset
            if year <= last_year:
                benefits[year] += lump / LIFE * (1 + growth) ** offset
    return benefits


def factor(lag, growth=D(0)):
    return sum(
        (1 + growth) ** offset / (1 + HURDLE) ** (offset + lag)
        for offset in range(LIFE)
    )


fitted = fitted_cohorts(D(881))
fits = scale(fitted, LIFETIME)
due = annualize(implied, 0)
ordinary = annualize(implied, 1)
swapped_costs = {year: gross[year] if year >= 4 else costs[year] for year in costs}
swapped_benefits = {year: costs[year] if year >= 4 else gross[year] for year in costs}
post_five = annualize({year: value for year, value in implied.items() if year >= 6}, 0)
for year in (4, 5):
    post_five[year] += implied[year]

scenarios = {
    "printed_net": (implied, costs),
    "literal_printed_gross_less_costs": (gross, costs),
    "swap_gross_headers_after_year_3": (swapped_benefits, swapped_costs),
    "published_wage_premium_minus_10_percent": (scale(implied, D("0.9")), costs),
    "published_remove_spillovers": (scale(implied, 1 / D("1.05")), costs),
    "annual_same_year_full_tail": (due, costs),
    "annual_next_year_full_tail": (ordinary, costs),
    "annual_same_year_to_year_30": (annualize(implied, 0, last_year=WINDOW), costs),
    "annual_next_year_to_year_30": (annualize(implied, 1, last_year=WINDOW), costs),
    "leave_years_4_5_lumped_then_annualize": (post_five, costs),
    "annual_same_year_5_percent_premium_growth": (annualize(implied, 0, D("0.05")), costs),
    "annual_next_year_5_percent_premium_growth": (annualize(implied, 1, D("0.05")), costs),
    "annual_same_year_fitted_cohorts_880_2": (
        annualize(scale(fitted_cohorts(D("880.2")), LIFETIME), 0), costs
    ),
    "annual_same_year_fitted_cohorts_880_7": (
        annualize(scale(fitted_cohorts(D("880.7")), LIFETIME), 0), costs
    ),
}
results = {label: report(*scenario) for label, scenario in scenarios.items()}

assert list(net.values()) == list(net_flows(implied, costs).values())[:WINDOW]
assert sum(gross[year] - costs[year] != net[year] for year in costs) == 27
assert abs(results["printed_net"]["npv"] - D(4148771)) < 1
assert round(results["printed_net"]["eirr"] * 100, 1) == D("15.4")
for label, eirr, npv in (
    ("published_wage_premium_minus_10_percent", "7.5", "-4.65"),
    ("published_remove_spillovers", "12.0", "-0.04"),
):
    assert round(results[label]["eirr"] * 100, 1) == D(eirr)
    assert round(results[label]["npv"] / D(1000000), 2) == D(npv)
assert max(abs(implied[year] - fits[year]) for year in range(4, 31)) < 1
assert all(abs(sum(stream.values()) - sum(implied.values())) < D("1e-30") for stream in (due, ordinary))
for lag, stream in enumerate((due, ordinary)):
    assert abs(pv(stream) - pv(implied) * factor(lag) / LIFE) < D("1e-30")
    truncated = {year: stream[year] for year in YEARS if year <= WINDOW}
    tail = {year: stream[year] for year in YEARS if year > WINDOW}
    terminal_value = pv(tail) * (1 + HURDLE) ** WINDOW
    truncated[WINDOW] += terminal_value
    assert abs(pv(truncated) - pv(stream)) < D("1e-30")

reconciliation = {}
for name, stream, lag in (("same_year", due, 0), ("next_year", ordinary, 1)):
    target = LIFE * pv(costs) / pv(implied)
    reconciliation[name] = {
        "cohort_pv_factor": factor(lag),
        "annual_value_multiplier_to_reproduce_lump": LIFE / factor(lag),
        "annual_value_multiplier_to_break_even": pv(costs) / pv(stream),
        "annual_real_premium_growth_to_reproduce_lump": bisect(
            lambda growth: factor(lag, growth) - LIFE, D(0), D("0.5")
        ),
        "annual_real_premium_growth_to_break_even": bisect(
            lambda growth: factor(lag, growth) - target, D(0), D("0.5")
        ),
        "year_30_terminal_value_of_earnings": sum(
            stream[year] / (1 + HURDLE) ** (year - WINDOW)
            for year in YEARS if year > WINDOW
        ),
    }

with (ROOT / "annual_cash_flows.csv").open("w", encoding="utf-8", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["year", "discount_factor_at_12pct"] + [
        f"{label}_{field}"
        for label in scenarios for field in ("costs", "benefits", "net", "discounted_net")
    ])
    for year in YEARS:
        discount = (1 + HURDLE) ** -year
        line = [year, str(discount)]
        for benefits, scenario_costs in scenarios.values():
            cost = scenario_costs.get(year, D(0))
            benefit = benefits.get(year, D(0))
            line.extend(map(str, (cost, benefit, benefit - cost, (benefit - cost) * discount)))
        writer.writerow(line)

with (ROOT / "cohort_reconstruction.csv").open("w", encoding="utf-8", newline="") as output:
    writer = csv.writer(output)
    writer.writerow([
        "cohort_year", "implied_gross_benefit", "implied_graduates", "fitted_graduates",
        "fitted_lifetime_gross_benefit", "observed_minus_fitted",
        "implied_annual_benefit", "cohort_pv_same_year", "cohort_pv_next_year",
    ])
    for year in fitted:
        value = implied[year]
        per_year = value / LIFE
        writer.writerow([
            year, value, value / LIFETIME, fitted[year], fits[year], value - fits[year],
            per_year, per_year * factor(0), per_year * factor(1),
        ])

with (ROOT / "results.json").open("w", encoding="utf-8", newline="\n") as output:
    json.dump({
        "valuation_year": 0,
        "hurdle": HURDLE,
        "employment_weighted_annual_benefit_with_spillovers": ANNUAL,
        "undiscounted_benefit_per_graduate": LIFETIME,
        "table_gross_to_net_identity_failures": 27,
        "max_absolute_lump_fit_residual": max(abs(implied[year] - fits[year]) for year in fitted),
        "scenarios": results,
        "reconciliation": reconciliation,
    }, output, default=str, indent=2)
    output.write("\n")

print("PASS: source series, baseline, two sensitivities, cohort fit, annual totals, and PV identities.")
for name, result in results.items():
    irr = result["eirr"]
    irr_text = f"{irr * 100:.6f}%" if irr is not None else "unreported"
    print(f"{name}: NPV {result['npv']:,.2f}, EIRR {irr_text}, clears 12% {result['clears_12_percent']}")
