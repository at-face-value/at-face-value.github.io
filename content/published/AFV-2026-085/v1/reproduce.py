"""Reproduce the risk conversion in AFV-2026-085.

Run: python release_v1.py
Family Connect and Support Program Evaluation, Final v3, October 2024,
Table 6 Panel D; Table 8; Appendix Table 5.
https://dcj.nsw.gov.au/documents/service-providers/deliver-services-to-children-and-families/community-and-family-support-program/evaluations/fcs-evaluation-report.pdf
"""
from decimal import Decimal as D

value = D("66761")
mean_cost = D("3143")
max_cost = D("7481")
for label, relative, absolute, base, reported_nnt in (
    ("Benchmark", D("0.172"), D("0.025"), D("0.147"), D("5.8")),
    ("Most conservative", D("0.128"), D("0.019"), D("0.148"), D("7.8")),
    ("Least conservative", D("0.230"), D("0.037"), D("0.162"), D("4.3")),
):
    print(f"{label}: relative {relative:.1%}, absolute {absolute:.1%}, baseline {base:.1%}")
    for name, rate in (
        ("Published input: relative as probability", relative),
        ("Absolute coefficient", absolute),
        ("Relative multiplied by baseline risk", relative * base),
    ):
        print(f"  {name:43} NNT {1/rate:6.2f} BCR (mean/max net cost) "
              f"{value*rate/mean_cost:.6f} / {value*rate/max_cost:.6f}")
    assert (1 / relative).quantize(D("0.1")) == reported_nnt
    for cost in (mean_cost, max_cost):
        assert value * absolute / cost < 1 < value * relative / cost
print(f"Absolute probability reductions to break even: "
      f"{mean_cost/value:.4%} (mean), {max_cost/value:.4%} (max)")
