"""Reproduce the simple payback checks for AFV-2026-084.

Run: python release_v1.py
Kottink et al. (2026), BMC Health Services Research 26:633,
abstract, financial results, Table 4 and Figure 3.
https://doi.org/10.1186/s12913-026-14391-8
"""
from decimal import Decimal as D

investment = D("1352792")
n = D("201725")
baseline = D("2.75")
alternative_operating = D("0.97")
alternative_including_acquisition = D("1.64")
labour_value = D("0.99") - D("0.39")
assert D("2842") * D("476") == investment
assert alternative_including_acquisition - alternative_operating == D("0.67")

for name, difference in (
    ("Results cash-flow basis: upfront acquisition once", baseline - alternative_operating),
    ("Upfront acquisition plus allocation in running cost", baseline - alternative_including_acquisition),
    ("Upfront acquisition once; no modelled labour value", baseline - alternative_operating - labour_value),
):
    annual = difference * n
    print(f"{name}: difference EUR {difference:.2f}/set; annual EUR {annual:,.2f}; "
          f"simple payback {investment/annual:.4f} years")

print(f"Table 4 cost decrease including asset allocation: "
      f"{(baseline-alternative_including_acquisition)/baseline:.4%}")
print(f"Cycles for unit recovery at EUR 1.78: {D('476')/(baseline-alternative_operating):.2f}")
