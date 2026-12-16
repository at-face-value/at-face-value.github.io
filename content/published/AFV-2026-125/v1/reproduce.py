"""Reproduce the FGC benefit scaling under an explicit one-client illustration.

Family Group Conferencing Evaluation v10 (2022), NSW DCJ, Tables 8/G, 16 and 17.
Python 3 standard library. Currency AUD.
"""
from decimal import Decimal as D

benefit = D(91032)
rows = (
    ("All", D(".155"), D(".255"), D(7914), D("1.6")),
    ("Aboriginal", D(".132"), D(".259"), D(8257), D("2.0")),
    ("Non-Aboriginal", D(".174"), D(".253"), D(7608), D("1.5")),
)
for group, absolute, baseline, unit_cost, reported_number in rows:
    report = benefit / (unit_cost * reported_number)
    illustration = benefit * absolute / unit_cost
    print(f"{group}: {absolute/baseline:.1%} relative, {absolute:.1%} absolute; "
          f"{1/absolute:.2f} eligible units per event; displayed BCR {report:.2f}; "
          f"one-client illustration BCR {illustration:.2f}")
    assert report > illustration > 1
print(f"Pooled independently affected client units per conference to match 7.2: "
      f"{D('7.2')/(benefit*D('.155')/D(7914)):.2f}")
