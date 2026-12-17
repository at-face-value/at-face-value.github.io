"""Reproduce the displayed cost accounting in Lee and Choe, Tables 3 and 4.

DOI: 10.1016/j.jvacx.2024.100521. Monetary operands are 2022 USD.
"""
from decimal import Decimal


def d(value):
    return Decimal(value)


def main():
    disease_costs = [d("15712968.9"), d("1957278.5"), d("630242.1")]
    vaccination_costs = [d("0"), d("9603122.5"), d("17898660.8")]
    printed_npv = [d("4152567.9"), d("2815934.0"), d("-6968501.9")]
    comparisons = [(1, 0), (2, 0), (2, 1)]
    net = []
    for option, comparator in comparisons:
        savings = disease_costs[comparator] - disease_costs[option]
        spending = vaccination_costs[option] - vaccination_costs[comparator]
        npv = savings - spending
        net.append(npv)
        print(f"{option} versus {comparator}: benefits {savings:,.1f}, "
              f"vaccination cost {spending:,.1f}, NPV {npv:,.1f}, "
              f"BCR {savings / spending:.9f}")

    # Bound from Table 4's separately displayed savings and spending cells.
    savings_cell = d("15082726.8")
    vaccination_cell = d("17898660.8")
    half_unit = d("0.05")
    low = (savings_cell - half_unit) - (vaccination_cell + half_unit)
    high = (savings_cell + half_unit) - (vaccination_cell - half_unit)
    bridged_npv = printed_npv[0] + printed_npv[2]
    print(f"Two versus zero printed NPV {printed_npv[1]:+,.1f}")
    print(f"Two versus zero NPV from printed one versus zero and two versus one "
          f"NPVs {bridged_npv:+,.1f}")
    print(f"Two versus zero NPV rounding interval [{low:,.2f}, {high:,.2f}]")
    print(f"Signed discrepancy {printed_npv[1] - net[1]:,.1f}")

    # The separately labelled direct ratio uses the direct vaccination-cost share.
    share = d("24.6") / d("40.0")
    for option, direct_savings in enumerate([d("12868158.1"), d("14124259.3")], 1):
        direct_cost = share * vaccination_costs[option]
        print(f"{option} versus zero, direct-cost BCR {direct_savings / direct_cost:.9f}")

    print(f"Signed net saving per case prevented, two versus zero {net[1] / d('202863'):.2f}")
    assert net[0] == printed_npv[0]
    assert net[2] == printed_npv[2]
    assert net[1] == savings_cell - vaccination_cell == bridged_npv == -printed_npv[1]
    assert high < 0


if __name__ == "__main__":
    main()
