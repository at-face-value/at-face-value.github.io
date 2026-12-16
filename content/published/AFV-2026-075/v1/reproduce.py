"""Reproduce the published-schedule check in AFV-2026-075.

Run: python release_v1.py
Source: Brackertz et al., Together Home Program Evaluation: Final Report,
October 2025, report pp. 42, 66, 68–69, Tables 13, 25 and 26.
https://www.ahuri.edu.au/sites/default/files/documents/2026-08/together-home-program-evaluation-final-report.pdf
All annual schedule values are AUD, expressed in FY2022/23 prices.
"""

from itertools import combinations
from math import fsum, log, log1p

WRAP_COSTS = (6_197_684, 13_573_661, 13_455_031, 12_119_938)
TOTAL_COSTS = (11_555_606, 26_671_905, 25_722_026, 20_245_248)
UPPER = (
    (-791_461, -109_773, 1_399_468, 1_399_468),  # public sector cost offsets
    (0, 1_005_917, 2_709_706, 2_709_706),  # client well-being
    (0, 220_365, 628_417, 628_417),  # wider societal well-being
)
LOWER = (
    (-445_365, -394_174, -84_466, -84_466),
    (71_570, 408_724, 872_946, 872_946),
    (0, 135_057, 418_343, 418_343),
)
LABELS = ("public", "client", "wider")
RATES = (0.03, 0.05, 0.07)
TIMINGS = (0, 0.5, 1)
PUBLISHED_COST_PVS = (39_808_331, 74_073_012)


def pv(flows, rate=0.05, first_period=1):
    return fsum(flow / (1 + rate) ** (i + first_period)
                for i, flow in enumerate(flows))


def sum_components(rows):
    return [sum(year) for year in zip(*rows)]


def main():
    for name, flows, published in zip(("Support", "Total"), (WRAP_COSTS, TOTAL_COSTS),
                                       PUBLISHED_COST_PVS):
        computed = pv(flows)
        assert abs(computed - published) < 1
        print(f"{name} cost PV: AUD {computed:,.2f} (published {published:,})")

    for name, rows, published in (("Upper", UPPER, 6_869_958), ("Lower", LOWER, 1_208_623)):
        flows = sum_components(rows)
        reconstructed = pv(flows)
        gap = reconstructed - published
        implied_first_period = log(pv(flows, first_period=0) / published) / log1p(0.05)
        implied_last_year = (published - pv(flows[:3])) * (1.05 ** 4)
        from_three_years = pv(flows[:3])
        print(f"\n{name} estimates")
        print(f"Annual totals: {flows}; undiscounted total AUD {sum(flows):,}")
        print(f"Published PV {published:,}; reconstructed PV {reconstructed:,.2f}; "
              f"difference {gap:,.2f} ({gap / published:.2%})")
        print(f"Implied first period at 5%: {implied_first_period:.6f}")
        print(f"Without FY2023/24: {from_three_years:,.2f}; 2023/24 required "
              f"to yield published PV: {implied_last_year:,.2f}; "
              f"disclosed 2023/24 {flows[-1]:,}")
        for cost in PUBLISHED_COST_PVS:
            print(f"Cost {cost:,}; reconstructed BCR {reconstructed/cost:.6f}; "
                  f"NPV {reconstructed-cost:,.2f}; published-input BCR {published/cost:.6f}")

        for rate in RATES:
            for first_period in TIMINGS:
                val = pv(flows, rate, first_period)
                print(f"All rows, rate {rate:.0%}, first period {first_period:g}: {val:,.2f}")
        tests = []
        for count in range(1, 4):
            for subset in combinations(range(3), count):
                subset_flows = sum_components([rows[i] for i in subset])
                if count < 3:
                    val = pv(subset_flows)
                    print(f"5%, years 1–4, {'+'.join(LABELS[i] for i in subset)}: {val:,.2f}")
                for end in (3, 4):
                    for rate in RATES:
                        for t in TIMINGS:
                            val = pv(subset_flows[:end], rate, t)
                            tests.append((abs(val-published), val, rate, t, end,
                                          "+".join(LABELS[i] for i in subset)))
        distance, val, rate, t, end, subset = min(tests)
        print(f"Closest tested subset/timing: {val:,.2f} ({subset}, {rate:.0%}, "
              f"first period {t:g}, {end} years); difference {distance:,.2f}")


if __name__ == "__main__":
    main()
