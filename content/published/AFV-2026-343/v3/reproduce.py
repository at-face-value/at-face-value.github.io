N = 433

def per_person(rate, value, days):
    return rate / 100_000 * value * days / 365.25

shown = per_person(480, 11_500_000, 80)
lo = per_person(479.5, 11_450_000, 79.5)
hi = per_person(480.5, 11_550_000, 80.5)
assert lo > 5391
print(f"Intermediate displayed inputs: {shown:,.2f} per person, {N*shown:,.2f} aggregate")
print(f"Difference from reported aggregate: {N*shown-2_334_000:,.2f}")
print(f"Rounding interval per person: {lo:,.2f} to {hi:,.2f}")
print(f"Substitute 214 at 80 days: {N*per_person(214, 11_500_000, 80):,.2f} aggregate")
days = 34_646 / N
for rate, value, reported_person, reported_total in (
    (189, 11_500_000, 4761, 2_062_000),
    (214, 11_500_000, 5391, 2_334_000),
    (480, 13_700_000, 14406, 6_238_000),
):
    person = per_person(rate, value, days)
    print(f"Reconciled rate {rate}: {person:,.2f} per person, {person*N:,.2f} aggregate")
    assert round(person) == reported_person and round(person * N, -3) == reported_total

for label, rate in (("conservative", 214), ("intermediate", 480), ("high", 480)):
    expected_deaths = N * 80 * rate / (365.25 * 100_000)
    assert expected_deaths < 0.46
    print(f"{label.capitalize()} counterfactual: {expected_deaths:.6f} expected deaths; "
          f"probability of any prevented death before conditioning at most {expected_deaths:.4%}")
