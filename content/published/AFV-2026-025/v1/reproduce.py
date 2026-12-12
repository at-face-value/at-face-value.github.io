"""Displayed Table 14-1 means, UK DfT/Arup 2026. Standard library only."""
from decimal import Decimal as D
forecast = [D(x) for x in "5.1 10.5 22.7 1.5 4.4 13.1 113.6 2.7 4.2 7.6".split()]
outturn = [D(x) for x in "4.7 8.1 17.4 1.5 3.5 12.2 257.9 1.6 5.6 2.5".split()]
for name, values in (("forecast", forecast), ("outturn", outturn)):
    print(name, "sum", sum(values), "all", sum(values)/10,
          "without_Portsmouth", (sum(values)-values[6])/9)
