"""Reproduce the displayed base-case comparison in Wannaadisai et al., Table 4.

DOI: 10.1080/13696998.2025.2610060. Costs use EUR, with no currency conversion.
"""
from decimal import Decimal


def main():
    qaly = {"PCV13": 96416365, "PCV15": 96421180, "PCV20": 96430859}
    disease_cost = {"PCV13": 346522127, "PCV15": 340046667, "PCV20": 326744171}
    vaccine_cost = {"PCV13": 59451983, "PCV15": 70955422, "PCV20": 98782751}
    total_cost = {"PCV13": 405974110, "PCV15": 411002089, "PCV20": 425526923}
    abstract_qaly = 96430859
    abstract_disease_savings_millions = Decimal("326.7")
    threshold = 40377
    print("Table 4, displayed strategy totals")
    for strategy in qaly:
        print(f"{strategy}: QALYs {qaly[strategy]:,}, disease cost "
              f"{disease_cost[strategy]:,}, total cost {total_cost[strategy]:,}")

    for comparator, expected_icer in [("PCV13", 1349), ("PCV15", 1501)]:
        incremental_qaly = qaly["PCV20"] - qaly[comparator]
        savings = disease_cost[comparator] - disease_cost["PCV20"]
        net_cost = total_cost["PCV20"] - total_cost[comparator]
        additional_vaccine_spending = vaccine_cost["PCV20"] - vaccine_cost[comparator]
        icer = Decimal(net_cost) / incremental_qaly
        net_benefit = threshold * incremental_qaly - net_cost
        print(f"PCV20 versus {comparator}: QALY gain {incremental_qaly:,}, "
              f"disease savings {savings:,}, incremental cost {net_cost:,}, "
              f"ICER {icer:,.6f}, NMB at {threshold:,} EUR/QALY {net_benefit:,}")
        print(f"  Additional vaccine costs minus disease savings: "
              f"{additional_vaccine_spending - savings:,} EUR")
        assert round(icer) == expected_icer
        assert abs(net_cost - (additional_vaccine_spending - savings)) <= 1
        assert net_benefit > 0

    print(f"Abstract QALYs equal PCV20 strategy total: {abstract_qaly == qaly['PCV20']}")
    scaled_disease_cost = Decimal(disease_cost["PCV20"]) / 1_000_000
    print(f"PCV20 strategy disease costs in millions: {scaled_disease_cost:.6f}, "
          f"rounds to abstract figure {scaled_disease_cost:.1f}")
    assert abstract_qaly == qaly["PCV20"]
    assert round(scaled_disease_cost, 1) == abstract_disease_savings_millions
    assert qaly["PCV20"] - qaly["PCV13"] == 14494
    assert disease_cost["PCV13"] - disease_cost["PCV20"] == 19777956


if __name__ == "__main__":
    main()

# Table 4, sum the two pneumonia settings within each quantity.
print('PCV20 residual pneumonia:', 280912 + 604357)
print('Projected pneumonia reduction vs PCV13:', 19325 + 5140)
