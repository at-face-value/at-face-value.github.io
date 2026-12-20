from math import erfc, sqrt
print('Apprenticeship normal check, printed and alternative SE for wage, and contract',
      erfc(abs(-150 / 847.2) / sqrt(2)), erfc(abs(-150 / 47.2) / sqrt(2)),
      erfc(abs(.110 / .010) / sqrt(2)), erfc(abs(.110 / .10) / sqrt(2)),
      erfc(abs(.147 / .118) / sqrt(2)))
