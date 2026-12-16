"""Check the Ontario 30-day savings explanation (JMIR e50483, Table 4)."""
from decimal import Decimal as D

ed, physician_all, index = D("237.42"), D("144.55"), D("97.98")
gross = D("1269.70") - D("758.37")
operating = D("149.12")
nonoverlap = ed + physician_all
double_count = nonoverlap + index
print(f"Nonoverlapping ED + physician: CAD {nonoverlap:.2f} ({nonoverlap/gross:.2%})")
print(f"With index day counted again: CAD {double_count:.2f} ({double_count/gross:.2%})")
print(f"Days 2–30 physician costs saved: CAD {physician_all-index:.2f}")
print(f"Printed totals check: CAD {gross:.2f} expenditure difference; CAD {gross-operating:.2f} after operating costs")
assert double_count.quantize(D("1")) == D(480)
assert nonoverlap / gross < D(".75")
