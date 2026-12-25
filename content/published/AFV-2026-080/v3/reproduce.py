"""Reproduce Table 4 from Nguyen et al. 2026, DOI 10.2147/OPTH.S599816.

Table 3 base case; Table 4 QALY and reimbursement scenarios; supplement 1
Thai Universal Coverage Scheme operation reimbursement. Positive incremental
net benefit favours immediate relative to delayed bilateral cataract surgery.
"""
from decimal import Decimal as D

value = D("160000")
dc_base, dq_base, second_eye_fee = D("-3335"), D(".005"), D("7000")
base = value * dq_base - dc_base
for scenario, effect in (("Base",dq_base),("5% QALY decrease",D("-.0065")),
                         ("10% QALY decrease",D("-.018")),("15% QALY decrease",D("-.0295"))):
    print(f"{scenario}: INMB THB {value*effect-dc_base:+,.2f}")
assert [value*e-dc_base for e in (dq_base,D("-.0065"),D("-.018"),D("-.0295"))]==[4135,2295,455,-1385]
for cut, published in [(D(".25"),D("-1585")),(D(".50"),D("165")),(D(".75"),D("1915"))]:
    uncollected = second_eye_fee * cut
    modeled_cost = dc_base + uncollected
    stated_margin = value*dq_base - modeled_cost
    transfer_only_margin = value*dq_base - dc_base
    assert modeled_cost == published
    print(f"{cut:.0%} reimbursement cut: payment difference THB {uncollected:,.2f}; "
          f"published incremental cost THB {modeled_cost:+,.2f}; "
          f"published-input INMB THB {stated_margin:+,.2f}; "
          f"transfer-only INMB THB {transfer_only_margin:+,.2f}")
assert base==D(4135) and base-second_eye_fee*D(".75")==D(-1115)
print("Transfer-only comparison holds published base resource quantities, shadow values and point QALYs fixed.")
print("No estimation of clinical effects, provider viability, resource responses or longer-term adoption.")
