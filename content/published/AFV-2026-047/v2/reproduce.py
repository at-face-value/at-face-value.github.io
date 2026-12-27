"""AFV-2026-047 v1: reconstruct all Table 2 net-health-benefit cells."""
from decimal import Decimal as D

# Yang et al., Scientific Reports 2025;15:44590, Table 2 (PMCID PMC12738571.1).
# Source: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12738571/fullTextXML
arms = {
    "chemotherapy": (D("374728"), D("10.07"), D("7.70")),
    "pembrolizumab": (D("336617"), D("12.21"), D("10.28")),
    "nivolumab + ipilimumab": (D("482416"), D("18.72"), D("15.58")),
}
wtp = D("100000")
for treatment, comparator, reported in (
    ("pembrolizumab", "chemotherapy", D("2.52")),
    ("nivolumab + ipilimumab", "chemotherapy", D("6.80")),
    ("nivolumab + ipilimumab", "pembrolizumab", D("3.84")),
):
    cost_t, ly_t, qaly_t = arms[treatment]
    cost_c, ly_c, qaly_c = arms[comparator]
    delta_cost = cost_t - cost_c
    delta_ly = ly_t - ly_c
    delta_qaly = qaly_t - qaly_c
    qaly_inhb = delta_qaly - delta_cost / wtp
    ly_inhb = delta_ly - delta_cost / wtp
    print(f"{treatment} vs {comparator}: reported {reported}; delta cost {delta_cost}; delta QALY {delta_qaly}; QALY INHB {qaly_inhb}; LY INHB {ly_inhb}")
    if treatment == "pembrolizumab":
        assert qaly_inhb.quantize(D("0.01")) == D("2.96")
        assert ly_inhb.quantize(D("0.01")) == reported
        lower = qaly_inhb - D("0.01001")
        upper = qaly_inhb + D("0.01001")
        assert lower > reported
        print(f"  QALY-INHB display-rounding bounds: {lower} to {upper}")
        print(f"  Difference from reported: {qaly_inhb - reported} QALY, ${(qaly_inhb - reported)*wtp}")
    else:
        assert qaly_inhb.quantize(D("0.01")) == reported

# Yang et al., Figure 2: centres of one-way sensitivity utility ranges.
for arm, limits in (('combination', (0.696, 1.044)), ('pembrolizumab', (0.674, 1.012))):
    print(f'{arm}: progression-free utility range centre = {sum(limits) / 2:.3f}')
