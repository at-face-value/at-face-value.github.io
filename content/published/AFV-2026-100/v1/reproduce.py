"""Check AFV-2026-100 from Mosly Table 1–2 and Kip Table 2.

Run: python release_v1.py
"""
from decimal import Decimal as D

cost = D(430125) - D(407285)
threshold = D(160000)
cohort_qalys = D("0.47"), D("0.52")
in_hospital_mortality = D("0.298"), D("0.218")
weighted = tuple(q * (1 - m) for q, m in zip(cohort_qalys, in_hospital_mortality))
assert weighted == (D("0.32994"), D("0.40664"))
for label, outcomes in (
    ("Published repeated survival weighting", weighted),
    ("Use imported cohort QALYs once (sensitivity)", cohort_qalys),
):
    delta = outcomes[1] - outcomes[0]
    print(f"{label}: comparator {outcomes[0]:.5f}, intervention {outcomes[1]:.5f}, "
          f"increment {delta:.5f}, ICER EGP {cost/delta:,.2f}/QALY, "
          f"incremental NMB at EGP {threshold:,} per QALY = EGP {threshold*delta-cost:,.2f}")
