"""Reconstruct Amies-Cull et al. 2026 cohort outcomes from Tables 1 and 2.

Inputs: final BMJ Open article, Table 1 completer counts, Table 2 per-person
100-year outcomes, Results cohort totals, and Discussion comparison figures.
Only printed inputs are used; reported cost-effectiveness modelling is not rerun.
"""

from decimal import Decimal as D

males = D("11374")
females = D("20379")
total = males + females

qaly_m = D("0.0958")
qaly_f = D("0.110")
nhs_m = D("65.0")
nhs_f = D("170")
social_m = D("50.9")
social_f = D("229")

qaly_total = males * qaly_m + females * qaly_f
qaly_per_completer = qaly_total / total
nhs_total = males * nhs_m + females * nhs_f
social_total = males * social_m + females * social_f

print(f"Completers: {total} ({males} male; {females} female)")
print(f"QALYs per completer: {qaly_per_completer:.6f}")
print(f"QALYs across completers: {qaly_total:.4f}")
print(f"NHS cost across completers: GBP {nhs_total:,.2f} = GBP {nhs_total / D('1000000'):.5f}m")
print(f"Social-care cost across completers: GBP {social_total:,.2f} = GBP {social_total / D('1000000'):.5f}m")
print(f"Discussion QALY ratio: {D('1.06') / qaly_per_completer:.3f}x")
print(f"Discussion NHS cost ratio: {D('234000000') / nhs_total:.3f}x")
print(f"Discussion social-care cost ratio: {D('281000000') / social_total:.3f}x")
literal_discussion_ratio = (D("234000000") + D("281000000")) / (total * D("1.06"))
print(f"Literal Discussion costs / Discussion QALYs, before intervention cost: GBP {literal_discussion_ratio:,.2f}/QALY")

assert total == D("31753")
assert nhs_total.quantize(D("1E+4")) == D("4200000")
assert social_total.quantize(D("1E+4")) == D("5250000")
assert D("0.0958") <= qaly_per_completer <= D("0.110")
