"""Reproduce the risk conversion in AFV-2026-085.

Run: python reproduce.py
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

# Risk and monetary fields are treated as closed display enclosures.
for label,p,r,delta in [('benchmark',147,172,25),('most conservative',148,128,19),('least conservative',162,230,37)]:
    u=D('0.0005')
    p,r,delta=[D(x)/1000 for x in (p,r,delta)]
    lower,upper=(p-u)*(r-u),(p+u)*(r+u)
    assert delta-u<=lower<=upper<=delta+u
    for cost in (mean_cost,max_cost):
        lo=(cost-D('.5'))/((value+D('.5'))*upper)
        hi=(cost+D('.5'))/((value-D('.5'))*lower)
        print(label,cost,'critical interval',round(lo,8),round(hi,8))
        assert 1<lo and (2>hi if cost==mean_cost and label!='most conservative' else 2<lo)
        if label=='benchmark' and cost==mean_cost:
            extra=(cost+D('.5'))/((value-D('.5'))*D('.14745')*(r-u))
            print('if Table 4 also binds',round(lo,8),round(extra,8))
            for k in (1,2): print('direct d only',k,k*value*delta-cost)
