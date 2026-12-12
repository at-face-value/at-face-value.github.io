"""AFV-2026-008: gross-benefit, cost and horizon arithmetic from Tables 12/14."""
from decimal import Decimal as D

for area, months, gross, cost in [
    ("West Midlands", 6, D("239775.94"), D(87000)),
    ("West Midlands", 12, D("282729.09"), D(87000)),
    ("Hampshire", 6, D("596066.44"), D(77250)),
    ("Hampshire", 12, D("858114.40"), D(77250)),
]:
    print(area, months, "gross", gross, "cost", cost,
          "BCR", gross / cost, "net_benefit", gross - cost)
