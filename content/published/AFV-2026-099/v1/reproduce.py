"""Audit generic probability and observed accounting identities, AFV-2026-099.

Run: python release_v1.py
Plata-Menchaca et al. (2026), Section 2.1, Tables 2–3.
The two combined model arms are listed in published table order.
"""
from decimal import Decimal as D

baseline, noncase_share = D('0.60'), D('0.70')
for arm, combined, table_false_positive in (
    ('First combined arm', D('0.80'), D('0.140')),
    ('Second combined arm', D('0.87'), D('0.091')),
):
    bound = baseline
    min_total_fpr = noncase_share * (1 - bound)
    total_fpr = noncase_share * (1 - combined)
    assert total_fpr == table_false_positive
    print(f"{arm}: reported combined specificity {combined:.2%}, OR upper bound {bound:.2%}, "
          f"excess {combined-bound:.2%} of noncases")
    print(f"  Whole-cohort false-positive weight {total_fpr:.2%}; OR lower bound {min_total_fpr:.2%}; "
          f"gap {min_total_fpr-total_fpr:.2%} of total")
