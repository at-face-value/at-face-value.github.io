"""Independent exact checks of Friend et al. 2026 Tables 6-8.

Inputs transcribed from the versioned publisher PDF, pp. 11-13.
"""
from decimal import Decimal as D, ROUND_HALF_UP


def penny(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


# Board label, baseline value, follow-up value, Table 6 adjusted change.
rows = [
    ("1.1", "85779", "95680", "6523.03"),
    ("1.2", "95642", "99533", "2563.49"),
    ("2", "145438", "193353", "31567.60"),
    ("3", "97250", "99508", "1487.63"),
    ("4.1", "128179", "137729", "6291.78"),
    ("4.2", "21049", "24225", "2092.43"),
    ("5", "125107", "148544", "15440.88"),
    ("6", "113192", "124948", "7745.15"),
]
factor = D("0.73") * D("0.95") ** 2
for board, before, after, reported in rows:
    delta = D(after) - D(before)
    print(board, "gross", delta, "reported", reported,
          "27pct_only", penny(delta * D("0.73")),
          "0.73x0.95x0.95", penny(delta * factor),
          "factor_matches", penny(delta * factor) == D(reported))

gross = D("923520") - D("811636")
reported = D("73711.98")
value_27_only = gross * D("0.73")
assert sum(D(b) for _, b, _, _ in rows) == D("811636")
assert sum(D(a) for _, _, a, _ in rows) == D("923520")
assert penny(gross * factor) == reported
print("overall_gross", gross, "reported", reported,
      "27pct_only", value_27_only, "difference", value_27_only - reported,
      "effective_retained_factor", reported / gross)

health, productivity, delivery = D("9.41"), D("79.10"), D("463.63")
print("reported_base_SROI", (reported / 39 + health + productivity) / delivery)
print("conditional_27pct_only_base_SROI", (value_27_only / 39 + health + productivity) / delivery)
for prod in (D("140.40"), D("223.90")):
    print("sensitivity_productivity", prod,
          "reported_value_SROI", (reported / 39 + health + prod) / D("868.95"),
          "27pct_only_SROI", (value_27_only / 39 + health + prod) / D("868.95"))

svb_gross = D(4) * D(13080) + D(4) * D(12470) + D(9) * D(36766)
print("SVB_Table_7", svb_gross * D("0.73") * D("0.75") * D("0.95"))
