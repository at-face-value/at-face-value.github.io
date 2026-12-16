"""Check annual cost coverage and NPV in Ghana eTransform ICR Annex 5 Table 4.

Transcribed visually from the issuer PDF, physical page 45. Values are USD m.
Blank spending cells in the projection are zero for this check.
"""
from math import fsum, log


YEARS = tuple(range(2019, 2034))
SPENDING = (9.59, 14.40, 14.40, 9.59, 9.59, *([0.] * 10))
GDP_IMPACT = (-58, 65, 77, 56, 61, 57, 55, 52, 49, 45, 42, 37, 32, 26, 20)
PRINTED_NET = (-67, 51, 63, 46, 61, 57, 55, 52, 49, 45, 42, 37, 32, 26, 20)
PUBLISHED_NPVS = {10: 220.13, 15: 267.55}
DISCOUNT = .10
COST_YEAR = YEARS.index(2023)


def npv(flows, rate=DISCOUNT, first_period=1.):
    return fsum(value / (1. + rate) ** (index + first_period)
                for index, value in enumerate(flows))


def irr(flows):
    low, high = 0., 2.
    assert npv(flows, low) > 0. > npv(flows, high)
    for _ in range(85):
        trial = (low + high) / 2
        if npv(flows, trial) > 0.:
            low = trial
        else:
            high = trial
    return (low + high) / 2


def net_bounds(gross, spend):
    cents_allowance = .005 if spend else 0.
    return gross - .5 - spend - cents_allowance, gross + .5 - spend + cents_allowance


def interval(flows, half_unit=.5):
    return [value - half_unit for value in flows], [value + half_unit for value in flows]


def format_bounds(low, high):
    return f"[{low:.6f}, {high:.6f}]"


def scenario_intervals(horizon):
    expenditure_low, expenditure_high = zip(*[net_bounds(gross, spend)
                                              for gross, spend in zip(GDP_IMPACT[:horizon],
                                                                      SPENDING[:horizon])])
    reported_low, reported_high = interval(PRINTED_NET[:horizon])
    compatible_low = [max(a, b) for a, b in zip(reported_low, expenditure_low)]
    compatible_high = [min(a, b) for a, b in zip(reported_high, expenditure_high)]
    contradictions = [year for year, a, b in zip(YEARS, compatible_low, compatible_high) if a > b]
    assert contradictions == [2023]
    compatible_low[COST_YEAR] = expenditure_low[COST_YEAR]
    compatible_high[COST_YEAR] = expenditure_high[COST_YEAR]
    return reported_low, reported_high, compatible_low, compatible_high


def main():
    print("USD millions. Full-year spending included if listed in the spending row.")
    print(f"Spending all five displayed years: {sum(SPENDING):.2f}. Spending first four: "
          f"{sum(SPENDING[:4]):.2f}. Annex 3 actual connectivity-component disbursement: 57.51.")
    print(f"2023 displayed net range: {format_bounds(60.5, 61.5)}.")
    print(f"2023 gross GDP impact less spending range: {format_bounds(*net_bounds(61, 9.59))}.")
    print(f"Present value of the visible 2023 spend at 10% in period five: "
          f"{9.59 / 1.10 ** 5:.6f}.")
    date_ranges = []
    for horizon, printed_npv in PUBLISHED_NPVS.items():
        reported_low, reported_high, compatible_low, compatible_high = scenario_intervals(horizon)
        direct = npv(PRINTED_NET[:horizon])
        corrected = npv([benefit - cost for benefit, cost
                         in zip(GDP_IMPACT[:horizon], SPENDING[:horizon])])
        print(f"{horizon}-year source NPV {printed_npv:.2f}. Reported net row PV {direct:.6f} "
              f"with annual rounding range {format_bounds(npv(reported_low), npv(reported_high))}.")
        print(f"{horizon}-year direct gross-minus-cost PV {corrected:.6f}. "
              f"Range preserving all compatible displayed annual net cells and including 2023 spend "
              f"{format_bounds(npv(compatible_low), npv(compatible_high))}.")
        assert npv(reported_low) < printed_npv < npv(reported_high)
        assert npv(compatible_high) < printed_npv
        print("  First period: gross-minus-spend compatible PV interval.")
        for first_period in (0., .5, 1., 1.5, 2.):
            low = npv(compatible_low, first_period=first_period)
            high = npv(compatible_high, first_period=first_period)
            print(f"  {first_period:.1f}: {format_bounds(low, high)}")
        timing_low = 1. + log(npv(compatible_low) / (printed_npv + .005)) / log(1. + DISCOUNT)
        timing_high = 1. + log(npv(compatible_high) / (printed_npv - .005)) / log(1. + DISCOUNT)
        date_ranges.append((timing_low, timing_high))
        print(f"  Fractional first-period values compatible with headline NPV alone: "
              f"{format_bounds(timing_low, timing_high)}.")
        print(f"  Displayed net-row IRR: {irr(PRINTED_NET[:horizon]):.6%}. "
              f"Annual-rounding IRR range: {format_bounds(100 * irr(reported_low), 100 * irr(reported_high))}%.")
        print(f"  Annual-rounding IRR range allowing 2023 spend and matching other compatible rows: "
              f"{format_bounds(100 * irr(compatible_low), 100 * irr(compatible_high))}%.")

    _, _, long_low, long_high = scenario_intervals(15)
    tail_low = npv(long_low[10:], first_period=11.)
    tail_high = npv(long_high[10:], first_period=11.)
    delta_printed = PUBLISHED_NPVS[15] - PUBLISHED_NPVS[10]
    timing_low = 1. + log(tail_low / (delta_printed + .01)) / log(1. + DISCOUNT)
    timing_high = 1. + log(tail_high / (delta_printed - .01)) / log(1. + DISCOUNT)
    print(f"First-period range for the published 15-year less 10-year NPV difference, "
          f"including rounding of both headlines: {format_bounds(timing_low, timing_high)}.")
    earliest = max(timing_low, *(bounds[0] for bounds in date_ranges))
    latest = min(timing_high, *(bounds[1] for bounds in date_ranges))
    assert earliest > latest
    print(f"Joint necessary first-period intervals do not overlap: "
          f"required earliest {earliest:.6f}, permitted latest {latest:.6f}.")


if __name__ == "__main__":
    main()
