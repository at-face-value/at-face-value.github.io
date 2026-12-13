"""AFV-2026-063: reconstruct the reported BCA and benefit-category scope.

The operands are the official NCDOT XLSB cached cells identified in the note.
Standard library only. This does not re-estimate vehicle or emissions benefits.
"""

from decimal import Decimal as D

voc = D("274474509.12410986")             # Results!L8: vehicle operating costs
nonco2 = D("2400234.3065456934")          # Results!L12
other_env = D("2510168.4879353736")       # Results!L13
benefits = D("567803749.4776387")        # Results!L17
costs = D("84268840.28147012")           # Results!L18

print("Official workbook cached values, 2023 USD present value")
print("Vehicle operating costs (VOC):", voc)
print("Non-CO2 emissions:", nonco2)
print("Other environmental:", other_env)
print("Workbook emissions + other environmental:", nonco2 + other_env)
print("Memo's environmental-category total from all three rows:",
      voc + nonco2 + other_env)
print("VOC share of total benefits:", f"{100 * voc / benefits:.4f}%")
print("Total benefits:", benefits)
print("Total costs:", costs)
print("Reconstructed NPV:", benefits - costs)
print("Reconstructed BCR:", benefits / costs)
assert (benefits - costs).quantize(D("1")) == D("483534909")
assert (benefits / costs).quantize(D("0.01")) == D("6.74")
