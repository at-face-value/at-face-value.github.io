"""Reproduce the published examples and stated-method sensitivities in AFV-2026-076.

Run: python release_v1.py
Source: GAN Australia, The Return on Investment in Supporting Australian
Apprenticeships, 2025, pp. 9, 11–12, 14–15, 17–18, 20–21 and 23–24.
https://gan-australia.org/wp-content/uploads/sites/10/2025/10/The-ROI-in-Supporting-Australian-Apprenticeships-Sept2025.pdf
All monetary values are Australian dollars, as printed. No recalibration of
costs, subsidies, productivity rates or hurdle rates is assumed.
"""

from decimal import Decimal as D

TRADES = {
    # annual base award salary, annual total costs, annual charge-out,
    # published total cost, published total benefit, total subsidies
    "Automotive": (
        "44445.44 47980.40 49296.00 51084.80",
        "72423.77 70327.25 65745.04 64970.66",
        "36211.89 70327.25 98617.56 116947.18",
        "273466.72", "352103.88", "30000",
    ),
    "Electrical": (
        "58616.06 64781.18 64781.18 64781.18",
        "119760.79 112713.10 98760.48 94276.27",
        "59880.40 112713.10 148140.72 169697.29",
        "425510.64", "516431.50", "26000",
    ),
    "Carpentry": (
        "30556.24 36111.92 41667.60 50001.12",
        "56490.04 57023.38 60401.24 66890.27",
        "28245.02 57023.38 90601.85 120402.49",
        "240804.93", "316272.74", "20000",
    ),
    "GTO Engineering": (
        "42140.80 47980.40 49296.00 51084.80",
        "72285.42 76008.39 73985.88 73064.34",
        "36142.71 76008.39 110978.82 131515.80",
        "295344.02", "376045.72", "21400",
    ),
}


def decimals(values):
    return tuple(map(D, values.split()))


def revenue(base, rates):
    return tuple(2 * wage * p for wage, p in zip(base, rates))


def report(name, cost, benefits):
    print(f"{name:36} benefit {benefits:>12,.2f}  cost {cost:>12,.2f}  "
          f"net {benefits-cost:>12,.2f}  benefit/cost {benefits/cost:.6f}")


def main():
    trade_rates = decimals("0.25 0.50 0.75 0.90")
    for name, rows in TRADES.items():
        salary, annual_costs, observed = map(decimals, rows[:3])
        cost, benefit, subsidy = map(D, rows[3:])
        fitted = revenue(annual_costs, trade_rates)
        assert all(abs(a-b) <= D("0.015") for a, b in zip(fitted, observed)), name
        assert abs(sum(observed) + subsidy - benefit) <= D("0.01"), name
        assert abs(sum(annual_costs) - cost) <= D("0.01"), name
        documented = sum(revenue(salary, trade_rates)) + subsidy
        allowance = D("6068.72") if name == "Electrical" else D(0)
        broad_pay = [s * D("1.12") + allowance for s in salary]
        salary_plus_entitlements = sum(revenue(broad_pay, trade_rates)) + subsidy
        print(f"\n{name}: annual total-cost fits "
              f"{', '.join(f'{a:.3f}' for a in fitted)}")
        report("Published", cost, benefit)
        report("Base apprentice salary", cost, documented)
        report("Salary + 12% super + allowances", cost, salary_plus_entitlements)
        print(f"Published benefits above base-salary sensitivity: AUD {benefit-documented:,.2f}")

    salary = decimals("28106 32708")
    annual_costs = decimals("50185.02 48676.74")
    cost = sum(annual_costs)
    benefit = D("100370.04")
    assumptions = decimals("0.25 0.50")
    table = decimals("0.30 0.70")
    fitted = revenue((annual_costs[0], annual_costs[0]), table)
    assert all(abs(a-b) <= D("0.005") for a, b in zip(fitted, decimals("30111.01 70259.03")))
    same_year = revenue(annual_costs, table)
    print("\nBusiness Administration, two years, no subsidy")
    print(f"Fit using first-year total cost in both years: {fitted}")
    print(f"Using each year's own total cost and table rates: {same_year}")
    report("Published", cost, benefit)
    report("Base salary, assumption rates", cost, sum(revenue(salary, assumptions)))
    report("Base salary, table rates", cost, sum(revenue(salary, table)))
    report("Annual total cost, table rates", cost, sum(same_year))


if __name__ == "__main__":
    main()
