"""AFV-2026-056 v1: arithmetic from Sahoo et al. 2026 Tables 1 and 3.

Python standard library only. INR 1 crore = INR 10,000,000.
The calculations compare published cells; they do not rerun the authors' model.
"""
from decimal import Decimal as D

crore = D(10_000_000)
hearing_impaired = D(14_900_000)  # Table 3: 1.49 crore
need_rate = D("0.047")
printed_need = D(70_030)
printed_unilateral, printed_bilateral = D(24_510), D(45_520)
unit_unilateral, unit_bilateral = D(12_368), D(20_368)

print("AFV-2026-056 v1 | Table 3 source-cell reconstruction")
need_by_rate = hearing_impaired * need_rate
print("4.7% of 1.49 crore people:", need_by_rate)
print("Printed recipients:", printed_need)
print("Printed recipients as % of 1.49 crore:",
      printed_need / hearing_impaired * 100)
print("Printed fitting counts sum:", printed_unilateral + printed_bilateral)
for label, u, b in [("printed counts", printed_unilateral, printed_bilateral),
                    ("10x printed counts", 10 * printed_unilateral,
                     10 * printed_bilateral),
                    ("4.7%-derived 35/65 split", need_by_rate * D('.35'),
                     need_by_rate * D('.65'))]:
    one = u * unit_unilateral / crore
    two = b * unit_bilateral / crore
    print(label, "people:", u, b)
    print(label, "cost crore:", one, two, "total:", one + two)
print("Published component/total budgets, crore: 303 927 1230")

# Article Tables 2 and 3; HTAIn Table 6.
utility_increment = 0.832 - 0.601
print(f'Seven-year totals: {0.832 * 7:.3f}, {0.601 * 7:.3f}')
print(f'Three-year incremental QALYs: {utility_increment * 3:.3f}')
for cost in (8751, 16751):
    print(f'Three-year conditional cost per QALY: INR {cost / (utility_increment * 3):.2f}')
