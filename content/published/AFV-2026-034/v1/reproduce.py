"""Reproduce the Lang et al. 2024 base-case net-benefit comparison.

Inputs are from the publisher PDF abstract, Methods formula and Table 5.
Uses exact decimal arithmetic on printed numbers; QALYs are inferred from
the printed incremental cost and ICER to recover the model's hidden precision.
"""

from decimal import Decimal as D

incremental_cost = D("8034.40")
icer = D("37768.48")
wtp = D("38042.49")
abstract_inhb = D("0.05")
abstract_inmb = D("1852.49")
table_inhb = D("0.002")
table_inmb = D("58.29")

implied_incremental_qaly = incremental_cost / icer
reconstructed_inmb = wtp * implied_incremental_qaly - incremental_cost
reconstructed_inhb = reconstructed_inmb / wtp
abstract_implied_qaly = (abstract_inmb + incremental_cost) / wtp

print(f"Table 5 ICER-implied incremental QALY: {implied_incremental_qaly:.8f}")
print(f"Reconstructed INMB at stated WTP: ${reconstructed_inmb:.2f}")
print(f"Reconstructed INHB at stated WTP: {reconstructed_inhb:.6f} QALY")
print(f"Table 5 printed INMB / INHB: ${table_inmb:.2f} / {table_inhb} QALY")
print(f"Abstract printed INMB / INHB: ${abstract_inmb:.2f} / {abstract_inhb} QALY")
print(f"Incremental QALY needed for abstract INMB with Table 5 cost: {abstract_implied_qaly:.6f}")
print(f"Abstract INMB divided by Table 5 INMB: {abstract_inmb / table_inmb:.2f}")

assert reconstructed_inmb.quantize(D("0.01")) == table_inmb
assert reconstructed_inhb.quantize(D("0.001")) == table_inhb
assert abstract_implied_qaly > D("0.255")
